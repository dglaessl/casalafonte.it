"""Rental terms and privacy notice (texts approved on 25 Dec 2026). Run: python3 scripts/legal_content.py"""
import html, os
OWNER = "Daniel Glaessl, Via della Fonte, Loc. San Dalmazio, 56045 Pomarance (PI)"
LANGS = ["en", "de", "it", "nl", "da", "fr"]
NAMES = dict(en="English", de="Deutsch", it="Italiano", nl="Nederlands", da="Dansk", fr="Français")
COUNTRY = dict(en="Italy", de="Italien", it="Italia", nl="Italië", da="Italien", fr="Italie")
BACK = dict(en="Back to the house", de="Zurück zum Haus", it="Torna alla casa", nl="Terug naar het huis", da="Tilbage til huset", fr="Retour à la maison")
FORM = dict(en="message form", de="Nachrichtenformular", it="modulo di contatto", nl="berichtformulier", da="beskedformular", fr="formulaire de message")
TERMS = {
"en": ("Rental terms", [
("Who you rent from.", "Your contract is with {owner}. Our team from Convivum looks after the house and you on site."),
("Booking.", "Your booking is confirmed when your 30% deposit has been paid and you have received our confirmation by email. The contract is for a holiday stay only, for the dates and number of guests in the confirmation."),
("What is included.", "The price covers the whole property for up to seven guests, with final cleaning, bed linen, towels, pool heating, electricity, water, heating and internet. There are no service fees. Dogs cost €75 per stay, with a maximum of two."),
("Payment.", "The deposit is 30% of the total. The balance is due 30 days before arrival. We send you a secure payment link."),
("If you cancel.", "Up to 60 days before arrival we refund your deposit in full. After that, everything you have paid is non-refundable, unless we can rebook your dates. We recommend travel cancellation insurance."),
("If we have to cancel.", "We refund everything you have paid to us."),
("Arrival and departure.", "Check-in is from 4 pm, check-out by 10 am. Two days before you arrive, our team from Convivum sends you the check-in details."),
("Guest registration.", "Italian law requires us to register every guest. Our team from Convivum collects the identity details they need for this."),
("The house and garden.", "The garden is not fenced and there is a steep drop behind the lawn. The pool has no lifeguard. Please watch children and dogs at all times."),
("Care of the house.", "Please treat the house as your own and tell us about any damage straight away. You are responsible for damage that you, your guests or your dogs cause."),
("If something is wrong.", "Tell us as soon as you notice, so that we can put it right during your stay."),
("No right of withdrawal.", "The 14-day right of withdrawal for online purchases does not apply to holiday accommodation booked for specific dates. The cancellation terms in point 5 apply instead."),
("Law.", "Italian law applies. If you are a consumer, you keep the protection of the mandatory rules of the country where you live.")]),
"de": ("Mietbedingungen", [
("Euer Vertragspartner.", "Ihr schließt den Mietvertrag mit {owner}. Vor Ort kümmert sich unser Team von Convivum um das Haus und um euch."),
("Buchung.", "Eure Buchung ist verbindlich, sobald die Anzahlung von 30 % bezahlt ist und ihr unsere Bestätigung per E-Mail erhalten habt. Der Vertrag gilt nur für einen Ferienaufenthalt, für die Daten und die Personenzahl in der Bestätigung."),
("Was enthalten ist.", "Der Preis gilt für das ganze Anwesen und bis zu sieben Gäste, mit Endreinigung, Bettwäsche, Handtüchern, Poolheizung, Strom, Wasser, Heizung und Internet. Es gibt keine Servicegebühren. Hunde kosten 75 € pro Aufenthalt, höchstens zwei Hunde sind erlaubt."),
("Zahlung.", "Die Anzahlung beträgt 30 % des Gesamtpreises. Der Restbetrag ist 30 Tage vor Anreise fällig. Wir schicken euch dazu einen sicheren Zahlungslink."),
("Wenn ihr storniert.", "Bis 60 Tage vor Anreise erstatten wir die Anzahlung vollständig. Danach ist alles Bezahlte nicht erstattbar, außer wir können eure Tage neu vermieten. Wir empfehlen eine Reiserücktrittsversicherung."),
("Wenn wir absagen müssen.", "Wir erstatten alles, was ihr an uns bezahlt habt."),
("An- und Abreise.", "Check-in ist ab 16 Uhr, Check-out bis 10 Uhr. Zwei Tage vor eurer Anreise schickt euch unser Team von Convivum alle Details zum Check-in."),
("Anmeldung der Gäste.", "In Italien müssen wir alle Gäste anmelden. Unser Team von Convivum fragt die dafür nötigen Ausweisdaten bei euch ab."),
("Haus und Garten.", "Der Garten ist nicht eingezäunt, und hinter dem Rasen fällt das Gelände steil ab. Der Pool ist nicht beaufsichtigt. Bitte behaltet Kinder und Hunde immer im Blick."),
("Umgang mit dem Haus.", "Bitte behandelt das Haus wie euer eigenes und meldet uns Schäden sofort. Für Schäden, die ihr, eure Mitreisenden oder eure Hunde verursachen, haftet ihr."),
("Wenn etwas nicht stimmt.", "Sagt uns gleich Bescheid, damit wir es noch während eures Aufenthalts beheben können."),
("Kein Widerrufsrecht.", "Das 14-tägige Widerrufsrecht für Online-Käufe gilt nicht für Ferienunterkünfte, die für einen bestimmten Zeitraum gebucht werden. Es gelten die Stornobedingungen in Punkt 5."),
("Recht.", "Es gilt italienisches Recht. Wenn ihr als Verbraucher bucht, behaltet ihr den Schutz der zwingenden Vorschriften des Landes, in dem ihr lebt.")]),
"it": ("Condizioni di locazione", [
("Da chi affittate.", "Il contratto è con {owner}. Sul posto, il nostro team di Convivum si prende cura della casa e di voi."),
("Prenotazione.", "La prenotazione è confermata quando avete versato l'acconto del 30% e ricevuto la nostra conferma via email. Il contratto vale solo per un soggiorno turistico, per le date e il numero di ospiti indicati nella conferma."),
("Cosa è incluso.", "Il prezzo comprende l'intera proprietà per un massimo di sette ospiti, con pulizia finale, biancheria da letto, asciugamani, riscaldamento della piscina, elettricità, acqua, riscaldamento e internet. Non ci sono costi di servizio. I cani costano 75 € a soggiorno, per un massimo di due."),
("Pagamento.", "L'acconto è il 30% del totale. Il saldo è dovuto 30 giorni prima dell'arrivo. Vi inviamo un link di pagamento sicuro."),
("Se cancellate.", "Fino a 60 giorni prima dell'arrivo rimborsiamo interamente l'acconto. Dopo, quanto già pagato non è rimborsabile, a meno che non riusciamo a riaffittare le vostre date. Consigliamo un'assicurazione di annullamento viaggio."),
("Se dobbiamo cancellare noi.", "Vi rimborsiamo tutto ciò che ci avete pagato."),
("Arrivo e partenza.", "Il check-in è dalle 16, il check-out entro le 10. Due giorni prima dell'arrivo il nostro team di Convivum vi invia i dettagli per il check-in."),
("Registrazione degli ospiti.", "La legge italiana ci obbliga a registrare ogni ospite. Il nostro team di Convivum vi chiederà i dati dei documenti necessari."),
("La casa e il giardino.", "Il giardino non è recintato e dietro il prato c'è un forte dislivello. La piscina non è sorvegliata. Tenete sempre d'occhio bambini e cani."),
("Cura della casa.", "Trattate la casa come se fosse vostra e segnalateci subito eventuali danni. Siete responsabili dei danni causati da voi, dai vostri ospiti o dai vostri cani."),
("Se qualcosa non va.", "Avvisateci appena ve ne accorgete, così possiamo rimediare durante il soggiorno."),
("Nessun diritto di recesso.", "Il diritto di recesso di 14 giorni per gli acquisti online non si applica agli alloggi per vacanze prenotati per date specifiche. Valgono invece le condizioni di cancellazione del punto 5."),
("Legge applicabile.", "Si applica la legge italiana. Se siete consumatori, conservate la tutela delle norme imperative del Paese in cui vivete.")]),
"nl": ("Huurvoorwaarden", [
("Van wie jullie huren.", "Jullie sluiten het contract met {owner}. Ter plaatse zorgt ons team van Convivum voor het huis en voor jullie."),
("Boeking.", "De boeking is bevestigd zodra de aanbetaling van 30% is betaald en jullie onze bevestiging per e-mail hebben ontvangen. Het contract geldt alleen voor een vakantieverblijf, voor de data en het aantal gasten in de bevestiging."),
("Wat is inbegrepen.", "De prijs geldt voor het hele huis en terrein, voor maximaal zeven gasten, met eindschoonmaak, beddengoed, handdoeken, zwembadverwarming, elektriciteit, water, verwarming en internet. Er zijn geen servicekosten. Honden kosten € 75 per verblijf, met een maximum van twee."),
("Betaling.", "De aanbetaling is 30% van het totaal. Het restbedrag betalen jullie 30 dagen voor aankomst. We sturen jullie een beveiligde betaallink."),
("Als jullie annuleren.", "Tot 60 dagen voor aankomst betalen we de aanbetaling volledig terug. Daarna wordt wat al betaald is niet terugbetaald, tenzij we jullie data opnieuw kunnen verhuren. We raden een annuleringsverzekering aan."),
("Als wij moeten annuleren.", "Dan betalen we alles terug wat jullie aan ons hebben betaald."),
("Aankomst en vertrek.", "Inchecken kan vanaf 16.00 uur, uitchecken tot 10.00 uur. Twee dagen voor aankomst stuurt ons team van Convivum jullie de details voor het inchecken."),
("Registratie van gasten.", "Volgens de Italiaanse wet moeten we alle gasten registreren. Ons team van Convivum vraagt de identiteitsgegevens op die daarvoor nodig zijn."),
("Huis en tuin.", "De tuin is niet omheind en achter het gazon is een steile helling. Er is geen toezicht bij het zwembad. Houd kinderen en honden altijd in het oog."),
("Zorg voor het huis.", "Behandel het huis alsof het van jullie is en meld schade meteen. Jullie zijn aansprakelijk voor schade die jullie zelf, jullie medereizigers of jullie honden veroorzaken."),
("Als er iets niet klopt.", "Laat het ons meteen weten, dan kunnen we het nog tijdens jullie verblijf oplossen."),
("Geen herroepingsrecht.", "Het herroepingsrecht van 14 dagen voor online aankopen geldt niet voor vakantieverblijven die voor bepaalde data worden geboekt. In plaats daarvan gelden de annuleringsvoorwaarden in punt 5."),
("Recht.", "Italiaans recht is van toepassing. Boeken jullie als consument, dan houden jullie de bescherming van de dwingende regels van het land waar jullie wonen.")]),
"da": ("Lejebetingelser", [
("Hvem I lejer af.", "I indgår aftalen med {owner}. På stedet tager vores team fra Convivum sig af huset og af jer."),
("Booking.", "Bookingen er bekræftet, når depositummet på 30 % er betalt, og I har modtaget vores bekræftelse på e-mail. Aftalen gælder kun et ferieophold, for de datoer og det antal gæster, der står i bekræftelsen."),
("Hvad er inkluderet.", "Prisen dækker hele stedet for op til syv gæster, med slutrengøring, sengetøj, håndklæder, poolopvarmning, el, vand, varme og internet. Der er ingen servicegebyrer. Hunde koster 75 € pr. ophold, højst to hunde."),
("Betaling.", "Depositummet er 30 % af den samlede pris. Restbeløbet betales 30 dage før ankomst. Vi sender jer et sikkert betalingslink."),
("Hvis I afbestiller.", "Indtil 60 dage før ankomst refunderer vi hele depositummet. Derefter refunderes det betalte ikke, medmindre vi kan leje jeres datoer ud igen. Vi anbefaler en afbestillingsforsikring."),
("Hvis vi må aflyse.", "Så refunderer vi alt, hvad I har betalt til os."),
("Ankomst og afrejse.", "Indtjekning er fra kl. 16, udtjekning senest kl. 10. To dage før ankomst sender vores team fra Convivum jer detaljerne om indtjekning."),
("Registrering af gæster.", "Ifølge italiensk lov skal vi registrere alle gæster. Vores team fra Convivum beder om de id-oplysninger, der er nødvendige."),
("Hus og have.", "Haven er ikke indhegnet, og bag plænen falder terrænet stejlt. Der er ingen livredder ved poolen. Hold altid øje med børn og hunde."),
("Pas godt på huset.", "Behandl huset, som var det jeres eget, og giv os straks besked om skader. I hæfter for skader, som I, jeres medrejsende eller jeres hunde forårsager."),
("Hvis noget ikke er i orden.", "Sig til med det samme, så vi kan løse det under jeres ophold."),
("Ingen fortrydelsesret.", "Fortrydelsesretten på 14 dage ved onlinekøb gælder ikke for ferieboliger, der bookes til bestemte datoer. I stedet gælder afbestillingsbetingelserne i punkt 5."),
("Lovvalg.", "Italiensk ret gælder. Booker I som forbrugere, beholder I beskyttelsen efter de ufravigelige regler i det land, hvor I bor.")]),
"fr": ("Conditions de location", [
("Votre bailleur.", "Vous concluez le contrat avec {owner}. Sur place, notre équipe de Convivum s’occupe de la maison et de vous."),
("Réservation.", "Votre réservation est confirmée lorsque l’acompte de 30 % est payé et que vous avez reçu notre confirmation par e-mail. Le contrat porte uniquement sur un séjour de vacances, aux dates et pour le nombre de personnes indiqués dans la confirmation."),
("Ce qui est compris.", "Le prix couvre toute la propriété, pour sept personnes au maximum, avec le ménage final, le linge de lit, les serviettes, le chauffage de la piscine, l’électricité, l’eau, le chauffage et internet. Il n’y a aucuns frais de service. Les chiens coûtent 75 € par séjour, deux au maximum."),
("Paiement.", "L’acompte représente 30 % du total. Le solde est à régler 30 jours avant l’arrivée. Nous vous envoyons un lien de paiement sécurisé."),
("Si vous annulez.", "Jusqu’à 60 jours avant l’arrivée, nous remboursons intégralement l’acompte. Passé ce délai, les sommes versées ne sont pas remboursables, sauf si nous parvenons à relouer vos dates. Nous vous conseillons une assurance annulation."),
("Si nous devons annuler.", "Nous vous remboursons tout ce que vous nous avez versé."),
("Arrivée et départ.", "L’arrivée se fait à partir de 16 h, le départ avant 10 h. Deux jours avant votre arrivée, notre équipe de Convivum vous envoie les détails pour l’arrivée."),
("Enregistrement des voyageurs.", "La loi italienne nous oblige à enregistrer chaque voyageur. Notre équipe de Convivum vous demandera les données d’identité nécessaires."),
("La maison et le jardin.", "Le jardin n’est pas clôturé et le terrain descend à pic derrière la pelouse. La piscine n’est pas surveillée. Gardez toujours un œil sur les enfants et les chiens."),
("Prendre soin de la maison.", "Traitez la maison comme la vôtre et signalez-nous tout dégât sans attendre. Vous êtes responsables des dégâts causés par vous, vos accompagnants ou vos chiens."),
("Si quelque chose ne va pas.", "Dites-le-nous dès que vous le remarquez, pour que nous puissions y remédier pendant votre séjour."),
("Pas de droit de rétractation.", "Le droit de rétractation de 14 jours pour les achats en ligne ne s’applique pas aux hébergements de vacances réservés à des dates précises. Les conditions d’annulation du point 5 s’appliquent."),
("Droit applicable.", "Le droit italien s’applique. Si vous réservez en tant que consommateurs, vous gardez la protection des règles impératives du pays où vous vivez.")]),
}
PRIV = {
"en": ("Privacy notice", [
("Who is responsible.", "{owner}. You can reach us through the {form} on this website."),
("When you send a request or book.", "We use your name, email address, dates, number of guests and message to answer you and to carry out your booking. Requests are stored in Gmail and a Google spreadsheet. Online bookings are processed by Smoobu, and card payments by Stripe. We never see your full card number."),
("When you stay with us.", "Our team from Convivum collects the identity details that Italian law requires for guest registration and passes them to the authorities."),
("Cookies.", "We use Google Ads cookies only if you accept them. They show us which ads bring visitors to the site and may be used to personalise ads. If you decline, no advertising cookies are set. You can change your mind by clearing the website data in your browser."),
("How long we keep data.", "Requests that don't become a booking are deleted after 12 months. Booking and payment records are kept as long as tax law requires."),
("Transfers.", "Some of these companies, such as Google and Stripe, may process data outside the EU. They use the safeguards that EU law provides for this. We, the owners, also live in the United States."),
("Your rights.", "You can ask us for a copy of your data, have it corrected or deleted, or object to its use. You can also complain to a data protection authority.")]),
"de": ("Datenschutz", [
("Wer verantwortlich ist.", "{owner}. Ihr erreicht uns über das {form} auf dieser Website."),
("Wenn ihr anfragt oder bucht.", "Wir verwenden euren Namen, eure E-Mail-Adresse, die Reisedaten, die Personenzahl und eure Nachricht, um euch zu antworten und eure Buchung abzuwickeln. Anfragen werden in Gmail und einer Google-Tabelle gespeichert. Online-Buchungen verarbeitet Smoobu, Kartenzahlungen Stripe. Eure vollständige Kartennummer sehen wir nie."),
("Wenn ihr bei uns wohnt.", "Unser Team von Convivum erfasst die Ausweisdaten, die das italienische Gesetz für die Anmeldung der Gäste verlangt, und gibt sie an die Behörden weiter."),
("Cookies.", "Cookies von Google Ads verwenden wir nur, wenn ihr zustimmt. Sie zeigen uns, welche Anzeigen Besucher auf die Seite bringen, und können zur Personalisierung von Anzeigen dienen. Wenn ihr ablehnt, werden keine Werbe-Cookies gesetzt. Ihr könnt eure Entscheidung ändern, indem ihr die Websitedaten in eurem Browser löscht."),
("Wie lange wir Daten aufbewahren.", "Anfragen, aus denen keine Buchung wird, löschen wir nach 12 Monaten. Buchungs- und Zahlungsunterlagen bewahren wir so lange auf, wie das Steuerrecht es verlangt."),
("Übermittlung.", "Einige dieser Unternehmen, etwa Google und Stripe, können Daten außerhalb der EU verarbeiten. Sie nutzen dafür die Garantien, die das EU-Recht vorsieht. Auch wir als Eigentümer leben in den USA."),
("Eure Rechte.", "Ihr könnt eine Kopie eurer Daten verlangen, sie berichtigen oder löschen lassen oder ihrer Verwendung widersprechen. Ihr könnt euch auch bei einer Datenschutzbehörde beschweren.")]),
"it": ("Informativa sulla privacy", [
("Titolare del trattamento.", "{owner}. Potete contattarci tramite il {form} di questo sito."),
("Quando inviate una richiesta o prenotate.", "Usiamo il vostro nome, l'indirizzo email, le date, il numero di ospiti e il messaggio per rispondervi e gestire la prenotazione. Le richieste sono conservate in Gmail e in un foglio di calcolo Google. Le prenotazioni online sono gestite da Smoobu, i pagamenti con carta da Stripe. Non vediamo mai il numero completo della vostra carta."),
("Quando soggiornate da noi.", "Il nostro team di Convivum raccoglie i dati dei documenti che la legge italiana richiede per la registrazione degli ospiti e li trasmette alle autorità."),
("Cookie.", "Usiamo i cookie di Google Ads solo se li accettate. Ci mostrano quali annunci portano visitatori al sito e possono servire a personalizzare gli annunci. Se rifiutate, non viene impostato alcun cookie pubblicitario. Potete cambiare idea cancellando i dati del sito nel browser."),
("Per quanto tempo conserviamo i dati.", "Le richieste che non diventano prenotazioni vengono cancellate dopo 12 mesi. I documenti di prenotazione e pagamento sono conservati per il tempo richiesto dalla legge fiscale."),
("Trasferimenti.", "Alcune di queste aziende, come Google e Stripe, possono trattare dati fuori dall'UE. Usano le garanzie previste dal diritto dell'UE. Anche noi proprietari viviamo negli Stati Uniti."),
("I vostri diritti.", "Potete chiederci una copia dei vostri dati, farli correggere o cancellare, oppure opporvi al loro uso. Potete anche presentare reclamo a un'autorità per la protezione dei dati.")]),
"nl": ("Privacyverklaring", [
("Wie verantwoordelijk is.", "{owner}. Jullie bereiken ons via het {form} op deze website."),
("Als jullie een aanvraag sturen of boeken.", "We gebruiken jullie naam, e-mailadres, data, aantal gasten en bericht om te antwoorden en de boeking af te handelen. Aanvragen worden bewaard in Gmail en een Google-spreadsheet. Onlineboekingen worden verwerkt door Smoobu, kaartbetalingen door Stripe. Jullie volledige kaartnummer zien we nooit."),
("Als jullie bij ons verblijven.", "Ons team van Convivum verzamelt de identiteitsgegevens die de Italiaanse wet voor de registratie van gasten vereist en geeft ze door aan de autoriteiten."),
("Cookies.", "We gebruiken cookies van Google Ads alleen als jullie ze accepteren. Ze laten ons zien welke advertenties bezoekers naar de site brengen en kunnen worden gebruikt om advertenties te personaliseren. Bij weigering worden geen advertentiecookies geplaatst. Jullie kunnen van gedachten veranderen door de websitegegevens in de browser te wissen."),
("Hoe lang we gegevens bewaren.", "Aanvragen die geen boeking worden, verwijderen we na 12 maanden. Boekings- en betalingsgegevens bewaren we zolang de belastingwet dat vereist."),
("Doorgifte.", "Sommige van deze bedrijven, zoals Google en Stripe, kunnen gegevens buiten de EU verwerken. Ze gebruiken daarvoor de waarborgen die het EU-recht biedt. Ook wij, de eigenaren, wonen in de Verenigde Staten."),
("Jullie rechten.", "Jullie kunnen een kopie van jullie gegevens vragen, ze laten corrigeren of verwijderen, of bezwaar maken tegen het gebruik. Jullie kunnen ook een klacht indienen bij een gegevensbeschermingsautoriteit.")]),
"da": ("Privatlivspolitik", [
("Hvem der er ansvarlig.", "{owner}. I kan kontakte os via vores {form} på denne hjemmeside."),
("Når I sender en forespørgsel eller booker.", "Vi bruger jeres navn, e-mailadresse, datoer, antal gæster og besked til at svare jer og gennemføre bookingen. Forespørgsler gemmes i Gmail og et Google-regneark. Onlinebookinger behandles af Smoobu og kortbetalinger af Stripe. Vi ser aldrig jeres fulde kortnummer."),
("Når I bor hos os.", "Vores team fra Convivum indsamler de id-oplysninger, som italiensk lov kræver til registrering af gæster, og giver dem videre til myndighederne."),
("Cookies.", "Vi bruger kun cookies fra Google Ads, hvis I accepterer dem. De viser os, hvilke annoncer der bringer besøgende til siden, og kan bruges til at tilpasse annoncer. Hvis I afviser, sættes der ingen annoncecookies. I kan ombestemme jer ved at slette webstedets data i browseren."),
("Hvor længe vi gemmer data.", "Forespørgsler, der ikke bliver til en booking, slettes efter 12 måneder. Booking- og betalingsoplysninger gemmes, så længe skattelovgivningen kræver det."),
("Overførsel.", "Nogle af disse virksomheder, f.eks. Google og Stripe, kan behandle data uden for EU. De bruger de garantier, som EU-retten giver mulighed for. Vi ejere bor også selv i USA."),
("Jeres rettigheder.", "I kan bede om en kopi af jeres data, få dem rettet eller slettet eller gøre indsigelse mod brugen. I kan også klage til en databeskyttelsesmyndighed.")]),
"fr": ("Protection des données", [
("Responsable.", "{owner}. Vous pouvez nous joindre par le {form} de ce site."),
("Quand vous envoyez une demande ou réservez.", "Nous utilisons votre nom, votre adresse e-mail, vos dates, le nombre de personnes et votre message pour vous répondre et gérer votre réservation. Les demandes sont conservées dans Gmail et dans une feuille de calcul Google. Les réservations en ligne sont traitées par Smoobu, les paiements par carte par Stripe. Nous ne voyons jamais votre numéro de carte complet."),
("Quand vous séjournez chez nous.", "Notre équipe de Convivum recueille les données d’identité exigées par la loi italienne pour l’enregistrement des voyageurs et les transmet aux autorités."),
("Cookies.", "Nous n’utilisons les cookies Google Ads que si vous les acceptez. Ils nous montrent quelles annonces amènent des visiteurs sur le site et peuvent servir à personnaliser les annonces. Si vous refusez, aucun cookie publicitaire n’est déposé. Vous pouvez changer d’avis en effaçant les données du site dans votre navigateur."),
("Durée de conservation.", "Les demandes qui ne deviennent pas une réservation sont supprimées après 12 mois. Les documents de réservation et de paiement sont conservés aussi longtemps que la loi fiscale l’exige."),
("Transferts.", "Certaines de ces entreprises, comme Google et Stripe, peuvent traiter des données hors de l’UE. Elles appliquent les garanties prévues par le droit de l’UE. Nous, les propriétaires, vivons aussi aux États-Unis."),
("Vos droits.", "Vous pouvez demander une copie de vos données, les faire corriger ou supprimer, ou vous opposer à leur utilisation. Vous pouvez aussi déposer une réclamation auprès d’une autorité de protection des données.")]),
}
CSS = ':root{--paper:#f5eee3;--ink:#2e2721;--muted:#6f6357;--rule:#e2d6c4}*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:19px/1.6 "EB Garamond",Garamond,Georgia,serif}main{max-width:760px;margin:0 auto;padding:24px}a{color:inherit}.top{border-bottom:1px solid var(--rule);padding-bottom:14px}.brand,h1{font-family:"Cormorant Garamond",Garamond,serif;font-weight:400}.brand{font-size:1.45rem;text-decoration:none}h1{font-size:clamp(2.1rem,6vw,3rem);line-height:1.1;margin:1.2rem 0 .8rem}.langs{font-size:.95rem;color:var(--muted);display:flex;flex-wrap:wrap;gap:.3rem 1rem;margin-top:1rem}li{margin:.75rem 0}ul{list-style:none;padding:0}.muted{color:var(--muted)}section[hidden]{display:none}'


def page(slug, data, tag, head):
    secs = []
    for l in LANGS:
        title, items = data[l]
        home = "/" if l == "en" else f"/{l}/"
        lis = []
        for a, b in items:
            t = html.escape(b, quote=False).replace("{owner}", f"{OWNER}, {COUNTRY[l]}").replace("{form}", f'<a href="{home}#request">{FORM[l]}</a>')
            lis.append(f"<li><strong>{html.escape(a, quote=False)}</strong> {t}</li>")
        hid = "" if l == "en" else " hidden"
        secs.append(f'<section lang="{l}" id="{l}"{hid} data-title="{title}">\n<p><a href="{home}">{BACK[l]}</a></p>\n<h1>{title}</h1>\n{head}<{tag}>\n' + "\n".join(lis) + f"\n</{tag}>\n</section>")
    nav = "".join(f'<a href="?l={l}" hreflang="{l}">{NAMES[l]}</a>' for l in LANGS)
    js = '(function(){var l=new URLSearchParams(location.search).get("l"),s=l&&document.getElementById(l);if(!s||s.tagName!=="SECTION")return;document.querySelectorAll("section").forEach(function(x){x.hidden=x!==s;});document.documentElement.lang=l;document.title="Casa La Fonte \\u00b7 "+s.dataset.title;})();'
    out = f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">\n<title>Casa La Fonte · {data["en"][0]}</title><link rel="stylesheet" href="/fonts/fonts.css"><style>{CSS}</style></head>\n<body><main><div class="top"><a class="brand" href="/">Casa La Fonte</a></div><nav class="langs">{nav}</nav>\n' + "\n".join(secs) + f"\n</main><script>{js}</script></body></html>\n"
    os.makedirs(slug, exist_ok=True)
    open(f"{slug}/index.html", "w", encoding="utf-8").write(out)


if __name__ == "__main__":
    for d, n in ((TERMS, 13), (PRIV, 7)):
        for l in LANGS:
            assert len(d[l][1]) == n, l
    page("terms", TERMS, "ol", '<p class="muted">Casa La Fonte, San Dalmazio. CIN IT050027C25RW27RMD</p>\n')
    page("privacy", PRIV, "ul", "")
    print("terms/ and privacy/ written")
