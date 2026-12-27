"""Build the website's calendar files. Dates only: no guest names or other details are written.

Two modes, chosen by CALENDAR_MASTER in .github/workflows/availability.yml:

  airbnb  (until the switch) Airbnb is the master calendar.
          busy.json and traum.ics = Airbnb's export (which contains the Vrbo bookings) + website bookings.
  smoobu  (after Airbnb is connected to Smoobu directly) Smoobu is the master calendar.
          busy.json and traum.ics = everything in Smoobu: Airbnb, Booking.com, website, the Vrbo
          import and the closed periods. Airbnb's export is no longer read.

Private links, from GitHub secrets:
  AIRBNB_ICAL  Airbnb's calendar export (airbnb mode only)
  SMOOBU_ICAL  Smoobu's detailed calendar (.../ical/detail/...). It names the source of each stay.

Writes:
  busy.json    blocked nights for the website, as [start, end) pairs
  traum.ics    for Traum-Ferienwohnungen only. Traum treats the end date as the last night, so end
               dates are one day later here. Do not import it anywhere else.
  vrbo.ics     for Vrbo only. smoobu mode: every stay except those Smoobu took from Vrbo (sending
               Vrbo its own bookings back would keep cancelled ones blocked for ever).
               airbnb mode: the same as direct.ics, so the address already works before the switch.
  direct.ics   stays in Smoobu that did not come from Airbnb, for import into Airbnb and Vrbo
               (direct-2/3/4.ics are identical copies for Airbnb). Not needed after the switch.
"""
import datetime, json, os, re, sys, urllib.request

ONE = datetime.timedelta(days=1)


def day(v):
    return datetime.date(int(v[:4]), int(v[4:6]), int(v[6:8]))


def events(text):
    """All-day events as (start, end, raw text)."""
    text = re.sub(r"\r?\n[ \t]", "", text)  # unfold long lines
    out = []
    for ev in re.findall(r"BEGIN:VEVENT(.*?)END:VEVENT", text, re.S):
        s = re.search(r"^DTSTART(?:;VALUE=DATE)?:(\d{8})\s*$", ev, re.M)
        e = re.search(r"^DTEND(?:;VALUE=DATE)?:(\d{8})\s*$", ev, re.M)
        if s and e and day(e.group(1)) > day(s.group(1)):
            out.append((day(s.group(1)), day(e.group(1)), ev))
    return out


VRBO_NAMES = ("vrbo", "fewo", "homeaway")  # how the Vrbo calendar import may be named in Smoobu
MAX_FREED = 45  # smoobu mode: refuse to free more nights than this in one run (see main)


def portal(ev):
    m = re.search(r"Portal:\s*([^\\\r\n]*)", ev)
    return m.group(1).strip().lower() if m else ""


def spans_without(text, names):
    """Stays in Smoobu's detailed calendar whose source is none of `names`."""
    spans = set()
    for a, b, ev in events(text):
        if any(n in portal(ev) for n in names):
            continue
        spans.add((a, b))
    return sorted(spans)


def direct_spans(text):
    """Stays in Smoobu's detailed calendar that did not come from Airbnb."""
    return spans_without(text, ("airbnb",))


def nights(spans, today):
    out = set()
    for a, b in spans:
        d = max(a, today)
        while d < b:
            out.add(d)
            d += ONE
    return out


def merge(spans):
    merged = []
    for a, b in sorted(spans):
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return merged


def ics(spans, name, extra_day):
    """Fixed DTSTAMP, so the file only changes when dates do."""
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", f"PRODID:-//casalafonte.it//{name}//EN", "CALSCALE:GREGORIAN"]
    for a, b in spans:
        end = b + ONE if extra_day else b
        lines += ["BEGIN:VEVENT", f"UID:{a:%Y%m%d}-{b:%Y%m%d}@casalafonte.it", "DTSTAMP:20261224T000000Z",
                  f"DTSTART;VALUE=DATE:{a:%Y%m%d}", f"DTEND;VALUE=DATE:{end:%Y%m%d}",
                  "SUMMARY:" + ("Belegt" if extra_day else "Booked"), "END:VEVENT"]
    return "\r\n".join(lines + ["END:VCALENDAR"]) + "\r\n"


def read(path):
    return open(path, newline="").read() if os.path.exists(path) else ""


def write(path, text):
    if read(path) != text:
        open(path, "w", newline="").write(text)
        print(path, "updated")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "casalafonte-availability"})
    text = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    if "BEGIN:VCALENDAR" not in text:
        raise ValueError("not a calendar")
    return text


def write_busy(merged):
    busy = [[a.isoformat(), b.isoformat()] for a, b in merged]
    try:
        same = json.loads(read("busy.json")).get("busy") == busy
    except Exception:
        same = False
    if not same:
        now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes")
        write("busy.json", json.dumps({"updated": now, "busy": busy}, indent=0) + "\n")
    write("traum.ics", ics(merged, "Traum availability", True))


def main():
    today = datetime.date.today()
    master = os.environ.get("CALENDAR_MASTER", "airbnb").strip().lower() or "airbnb"
    if master not in ("airbnb", "smoobu"):
        raise SystemExit("CALENDAR_MASTER must be airbnb or smoobu")
    failed = False

    smoobu = os.environ.get("SMOOBU_ICAL", "").strip()
    smoobu_text = None
    direct = [(a, b) for a, b, _ in events(read("direct.ics"))]  # keep the last known state if Smoobu fails
    if not smoobu:
        if master == "smoobu":
            raise SystemExit("SMOOBU_ICAL is not set")
        direct = []
        print("SMOOBU_ICAL is not set: no website bookings")
    else:
        try:
            if "/ical/detail/" not in smoobu:
                raise ValueError("SMOOBU_ICAL must be the detailed link (/ical/detail/)")
            smoobu_text = fetch(smoobu)
            direct = direct_spans(smoobu_text)
        except Exception as err:
            failed = True
            print("Smoobu calendar could not be read, keeping the last dates:", type(err).__name__)
    direct = [(a, b) for a, b in direct if b >= today]

    def write_direct():
        write("direct.ics", ics(direct, "Website bookings", False))
        # Airbnb reads each imported calendar only every 3 hours. It gets the same file under four
        # names, linked at different times, so that one of them is read sooner.
        for n in (2, 3, 4):
            write("direct-%d.ics" % n, ics(direct, "Website bookings", False))

    if master == "smoobu":
        if smoobu_text is None:
            print("Smoobu is the master calendar and could not be read: all files stay as they are")
            return 1
        everything = [s for s in merge([(a, b) for a, b, _ in events(smoobu_text)]) if s[1] >= today]
        # Safety net. If Smoobu suddenly shows far fewer blocked nights (a closed period or an import
        # went missing), do not open those nights on the website, Traum and Vrbo. Cancelled bookings
        # free at most a few weeks. Run once with ALLOW_BIG_RELEASE=1 if the change is intended.
        try:
            old = [(datetime.date.fromisoformat(a), datetime.date.fromisoformat(b))
                   for a, b in json.loads(read("busy.json")).get("busy", [])]
        except Exception:
            old = []
        freed = len(nights(old, today) - nights(everything, today))
        if freed > MAX_FREED and os.environ.get("ALLOW_BIG_RELEASE", "").strip() != "1":
            print("Smoobu would free %d blocked nights at once (limit %d): nothing was changed. "
                  "Check the closed periods and calendar imports in Smoobu." % (freed, MAX_FREED))
            return 1
        write_direct()
        write_busy(everything)
        for_vrbo = [s for s in merge(spans_without(smoobu_text, VRBO_NAMES)) if s[1] >= today]
        write("vrbo.ics", ics(for_vrbo, "Availability for Vrbo", False))
        return 0

    write_direct()
    write("vrbo.ics", ics(direct, "Availability for Vrbo", False))
    airbnb = os.environ.get("AIRBNB_ICAL", "").strip()
    if not airbnb:
        raise SystemExit("AIRBNB_ICAL is not set")
    merged = [s for s in merge([(a, b) for a, b, _ in events(fetch(airbnb))] + direct) if s[1] >= today]
    write_busy(merged)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
