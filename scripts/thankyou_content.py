"""Thank-you page after an online booking. Smoobu sends guests to /thank-you/?b=1. Run: python3 scripts/thankyou_content.py"""
import html, os
LANGS = ["en", "de", "it", "nl", "da", "fr"]
T = {
"en": ("Thank you for booking our house!", [
 "Your stay at Casa La Fonte is confirmed. You will get an email with your dates in the next few minutes. If you can’t find it, please check your spam folder.",
 "The balance is due 30 days before you arrive. We will send you a secure payment link in time.",
 "Two days before you arrive, our team from Convivum sends you all the check-in details."],
 "Questions? Just reply to the confirmation email.", "All the best, Daniel and Eva", "Ideas for your stay", "Back to the house"),
"de": ("Vielen Dank für eure Buchung!", [
 "Euer Aufenthalt in der Casa La Fonte ist bestätigt. In den nächsten Minuten bekommt ihr eine E-Mail mit euren Daten. Falls ihr sie nicht findet, schaut bitte auch im Spam-Ordner nach.",
 "Der Restbetrag ist 30 Tage vor der Anreise fällig. Wir schicken euch rechtzeitig einen sicheren Zahlungslink.",
 "Zwei Tage vor der Anreise bekommt ihr von unserem Team von Convivum alle Details zum Check-in."],
 "Habt ihr Fragen? Antwortet einfach auf die Bestätigung.", "Viele Grüße, Daniel und Eva", "Ideen für euren Aufenthalt", "Zurück zum Haus"),
"it": ("Grazie per aver prenotato la nostra casa!", [
 "Il vostro soggiorno a Casa La Fonte è confermato. Nei prossimi minuti riceverete un’e-mail con le vostre date. Se non la trovate, controllate anche la cartella spam.",
 "Il saldo è dovuto 30 giorni prima dell’arrivo. Vi invieremo in tempo un link di pagamento sicuro.",
 "Due giorni prima dell’arrivo il nostro team di Convivum vi manda tutti i dettagli per il check-in."],
 "Avete domande? Rispondete semplicemente all’e-mail di conferma.", "Cari saluti, Daniel ed Eva", "Idee per il vostro soggiorno", "Torna alla casa"),
"nl": ("Bedankt voor jullie boeking!", [
 "Jullie verblijf in Casa La Fonte is bevestigd. Binnen enkele minuten krijgen jullie een e-mail met de data. Kun je die niet vinden, kijk dan ook in de spammap.",
 "Het restbedrag betaal je 30 dagen voor aankomst. We sturen jullie op tijd een beveiligde betaallink.",
 "Twee dagen voor aankomst stuurt ons team van Convivum jullie alle details over het inchecken."],
 "Vragen? Beantwoord gewoon de bevestigingsmail.", "Hartelijke groet, Daniel en Eva", "Ideeën voor jullie verblijf", "Terug naar het huis"),
"da": ("Tak, fordi I har booket vores hus!", [
 "Jeres ophold i Casa La Fonte er bekræftet. Om få minutter får I en e-mail med jeres datoer. Kan I ikke finde den, så kig også i spammappen.",
 "Restbeløbet betales 30 dage før ankomst. Vi sender jer et sikkert betalingslink i god tid.",
 "To dage før ankomst sender vores team fra Convivum jer alle oplysninger om check-in."],
 "Har I spørgsmål? Svar blot på bekræftelsen.", "Mange hilsner, Daniel og Eva", "Idéer til jeres ophold", "Tilbage til huset"),
"fr": ("Merci d’avoir réservé notre maison\u00a0!", [
 "Votre séjour à Casa La Fonte est confirmé. Vous recevrez dans quelques minutes un e-mail avec vos dates. Si vous ne le trouvez pas, regardez aussi dans vos courriers indésirables.",
 "Le solde est à régler 30 jours avant l’arrivée. Nous vous enverrons à temps un lien de paiement sécurisé.",
 "Deux jours avant votre arrivée, notre équipe de Convivum vous envoie toutes les informations pour l’arrivée."],
 "Des questions\u00a0? Répondez simplement à l’e-mail de confirmation.", "Bien à vous, Daniel et Eva", "Idées pour votre séjour", "Retour à la maison"),
}
CSS = ':root{--paper:#f5eee3;--ink:#2e2721;--muted:#6f6357;--rule:#e2d6c4;--cta:#a35c2e}*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:19px/1.6 "EB Garamond",Garamond,Georgia,serif}main{max-width:760px;margin:0 auto;padding:24px 24px 64px}a{color:inherit}.top{border-bottom:1px solid var(--rule);padding-bottom:14px}.brand,h1{font-family:"Cormorant Garamond",Garamond,serif;font-weight:400}.brand{font-size:1.45rem;text-decoration:none}h1{font-size:clamp(2.1rem,6vw,3rem);line-height:1.1;margin:1.6rem 0 .8rem}img{display:block;width:100%;height:auto;margin-top:24px;aspect-ratio:16/8;object-fit:cover}.go{display:flex;flex-wrap:wrap;gap:.8rem 1.6rem;align-items:center;margin-top:1.8rem}.cta{font-family:Figtree,sans-serif;font-size:.95rem;font-weight:500;line-height:1.2;background:var(--cta);color:#fff;border-radius:999px;padding:.85rem 1.6rem;text-decoration:none}section[hidden]{display:none}'
JS = '''(function(){var q=new URLSearchParams(location.search),L=["en","de","it","nl","da","fr"],l=q.get("l"),s={};
try{l=L.indexOf(l)>=0?l:localStorage.getItem("clf-lang");s=JSON.parse(localStorage.getItem("clf-checkout")||"{}")||{};}catch(e){}
if(L.indexOf(l)<0)l=(navigator.language||"en").slice(0,2);if(L.indexOf(l)<0)l="en";
L.forEach(function(k){document.getElementById(k).hidden=k!==l;});document.documentElement.lang=l;document.title="Casa La Fonte \\u00b7 "+document.getElementById(l).dataset.title;
/* Count the booking once, and only when Smoobu sent the guest here (?b=1). Value: the total shown on our website when the guest pressed the button. */
if(q.get("b")!=="1")return;try{if(sessionStorage.getItem("clf-counted"))return;sessionStorage.setItem("clf-counted","1");}catch(e){}
var p={send_to:"AW-18537138830/7MhtCKu7-9QdEI6VmYdF",currency:"EUR"};if(s.total>0&&s.total<50000&&Date.now()-s.at<864e5)p.value=s.total;gtag("event","conversion",p);
try{localStorage.removeItem("clf-checkout");}catch(e){}})();'''
TAG = '''<!-- Google tag (gtag.js) with Consent Mode: nothing is stored until the visitor accepts -->
<script>
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
var clfC=null;try{clfC=localStorage.getItem("clf-consent");}catch(e){}
gtag("consent","default",{ad_storage:clfC==="yes"?"granted":"denied",ad_user_data:clfC==="yes"?"granted":"denied",ad_personalization:clfC==="yes"?"granted":"denied",analytics_storage:clfC==="yes"?"granted":"denied",wait_for_update:500});
gtag("js",new Date());gtag("config","AW-18537138830");
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18537138830"></script>'''
if __name__ == "__main__":
    e = lambda x: html.escape(x, quote=False); secs = []
    for l in LANGS:
        h, ps, q, sign, ideas, back = T[l]; assert len(ps) == 3
        home = "/" if l == "en" else f"/{l}/"
        secs.append(f'<section lang="{l}" id="{l}"{"" if l == "en" else " hidden"} data-title="{e(h)}">\n<h1>{e(h)}</h1>\n' + "\n".join(f"<p>{e(p)}</p>" for p in ps) + f'\n<p>{e(q)}</p>\n<p>{e(sign)}</p>\n<div class="go"><a class="cta" href="{home}#wellbeing">{e(ideas)}</a><a href="{home}">{e(back)}</a></div>\n</section>')
    out = f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">\n<title>Casa La Fonte · {T["en"][0]}</title>\n<link rel="stylesheet" href="/fonts/fonts.css"><style>{CSS}</style>\n{TAG}</head>\n<body><main><div class="top"><a class="brand" href="/">Casa La Fonte</a></div>\n<img src="/img/house-pool-sm.webp" alt="">\n' + "\n".join(secs) + f"\n</main><script>{JS}</script></body></html>\n"
    os.makedirs("thank-you", exist_ok=True); open("thank-you/index.html", "w", encoding="utf-8").write(out); print("thank-you/ written")
