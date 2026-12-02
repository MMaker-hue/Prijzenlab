# =====================================================================
#  CT-uitdaging: lineaire grafieken in wiskunde en economie
#  VOS5 - vakoverstijgend (wiskunde + economie), computational thinking
#
#  Wat is er anders dan de eerste versie?
#  - Leerlingen VOORSPELLEN eerst; bij een fout antwoord (of als ze '?'
#    typen) wordt het probleem opgeknipt in kleine denkstappen
#    (decompositie) in plaats van één hint met bijna het antwoord.
#  - Na elke opgave een DOORVRAAG: leerlingen formuleren zelf een regel
#    (generaliseren) en vergelijken die met een modelantwoord.
#  - Snijpunten: leerlingen BOUWEN een stappenplan (algoritme), sporen een
#    fout op (debuggen), TESTEN het op evenwijdige lijnen en daarna VOERT
#    DE COMPUTER hun stappenplan uit op eigen invoer (Barendsen & Bruggink,
#    fase 2).
#  - Alle antwoorden worden opgeslagen in een tekstbestand, zodat de docent
#    kan zien welk CT-denken leerlingen laten zien.
#
#  Starten: python3 ct_lineaire_grafieken.py
# =====================================================================

import datetime
import re

LOG = []          # alles wat de leerling invult, voor de docent
score = 0         # opgaven uiteindelijk goed
zelfstandig = 0   # opgaven in één keer goed, zonder denkstappen
totaal = 0        # aantal opgaven


# ---------------------------------------------------------------------
#  Hulpfuncties
# ---------------------------------------------------------------------

def schoon(tekst):
    """Maak invoer vergelijkbaar: geen spaties, kleine letters, geen haakjes of euroteken."""
    t = tekst.strip().lower()
    for teken in ["€", "euro", "(", ")", "."]:
        if teken == "." and any(c.isdigit() for c in t):
            continue          # punt in een getal laten staan
        t = t.replace(teken, "")
    return t.strip()


def lees_getal(tekst):
    """Lees een getal, ook als '2,5', '€ 2', 'x = 2', '−2' of '2 euro'."""
    t = tekst.replace("−", "-").replace("–", "-")
    t = schoon(t).replace(",", ".").replace(" ", "")
    if "=" in t:
        t = t.split("=")[-1]
    try:
        return float(t)
    except ValueError:
        getallen = re.findall(r"-?\d+(?:\.\d+)?", t)   # '800boeken', 'p=2euro'
        return float(getallen[0]) if len(getallen) == 1 else None


OPTIE_RE = re.compile(r"\((\d)\)\s*(.+?)(?=\s+\(\d\)|$)")


def opties_uit(prompt):
    """Haal de keuzes uit de vraagtekst: '(1) steiler  (2) minder steil' -> {'1': 'steiler', ...}."""
    return {nr: schoon(tekst) for nr, tekst in OPTIE_RE.findall(prompt.replace("\n", " "))}


def is_goed(antwoord, juist, prompt=""):
    """juist is een getal, of een verzameling geldige keuzenummers/teksten.
    Bij keuzevragen mag de leerling het nummer typen ('1', '(1)', '1.', '1 steiler')
    of de tekst van de keuze zelf ('steiler', 'a', 'nee')."""
    if isinstance(juist, (int, float)):
        g = lees_getal(antwoord)
        return g is not None and abs(g - juist) < 1e-6

    a = schoon(antwoord)
    if not a:
        return False
    if a in juist:
        return True
    begin = re.match(r"^(\d+)(?!\d)", a)          # '1 steiler', '1.', '1)'
    if begin and begin.group(1) in juist:
        return True

    opties = opties_uit(prompt)
    def past(tekst):
        # exact, begin van de keuze, of een woord(groep) uit de keuze: 'steiler' past bij 'wordt steiler'
        return a == tekst or (len(a) >= 3 and (
            tekst.startswith(a) or a.startswith(tekst) or (" " + a) in (" " + tekst)))
    goed = any(past(opties[nr]) for nr in juist if nr in opties)
    fout = any(past(t) for nr, t in opties.items() if nr not in juist)
    return goed and not fout


def log(vraag, antwoord):
    LOG.append((vraag.strip(), antwoord.strip()))


def vraag(prompt, juist, uitleg, pogingen=2):
    """Een kleine denkstap. Twee pogingen, daarna volgt de uitleg."""
    for poging in range(pogingen):
        antwoord = input(prompt + "\n   > ")
        log(prompt, antwoord)
        if is_goed(antwoord, juist, prompt):
            print("   ✅ " + uitleg)
            return True
        if poging < pogingen - 1:
            print("   🤔 Nog niet. Lees de vraag nog eens rustig. (Typ het nummer van je keuze of een getal.)")
    print("   📌 Uitleg: " + uitleg)
    return False


def kop(nr, titel, ct):
    print()
    print("=" * 66)
    print(f"Opgave {nr} - {titel}")
    print(f"🧠 CT-strategie: {ct}")
    print("=" * 66)


def opgave(nr, titel, ct, context, hoofdvraag, juist, goed_uitleg, denkstappen):
    """Hoofdvraag eerst zelf proberen. Fout of '?' -> kleine denkstappen -> nog een poging."""
    global score, zelfstandig, totaal
    totaal += 1
    kop(nr, titel, ct)
    for regel in context:
        print(regel)
    print("(Weet je het niet? Typ ? en we knippen het probleem op in kleine stappen.)")

    antwoord = input(hoofdvraag + "\n   > ")
    log(hoofdvraag, antwoord)
    if antwoord.strip() != "?" and is_goed(antwoord, juist, hoofdvraag):
        print("   ✅ Goed, en helemaal zelf! " + goed_uitleg)
        score += 1
        zelfstandig += 1
        return

    print("   🔍 We knippen het probleem op in kleinere stappen (decompositie).")
    for stap in denkstappen:
        vraag(*stap)

    print("   ↩️  Terug naar de hoofdvraag. Gebruik wat je net hebt uitgezocht.")
    antwoord = input(hoofdvraag + "\n   > ")
    log(hoofdvraag + " (na denkstappen)", antwoord)
    if is_goed(antwoord, juist, hoofdvraag):
        print("   ✅ Goed! " + goed_uitleg)
        score += 1
    else:
        print("   📌 Het antwoord: " + goed_uitleg)


def doorvraag(tekst, modelantwoord):
    """Open vraag: de leerling formuleert zelf, vergelijkt en beoordeelt zichzelf."""
    print()
    print("💬 Doorvraag: " + tekst)
    eigen = input("   Jouw antwoord in één of twee zinnen:\n   > ")
    log("DOORVRAAG: " + tekst, eigen)
    print("   📖 Vergelijk met: " + modelantwoord)
    oordeel = input("   Klopt jouw antwoord hiermee? (j = ja / d = deels / n = nee)\n   > ")
    log("Zelfbeoordeling bij: " + tekst, oordeel)


KEUZE_1 = {"1"}
KEUZE_2 = {"2"}
KEUZE_3 = {"3"}


# ---------------------------------------------------------------------
#  Start
# ---------------------------------------------------------------------

print("Welkom bij de CT-uitdaging over lineaire grafieken!")
naam = input("Wat is je naam?\n   > ").strip() or "leerling"
print(f"Leuk dat je meedoet, {naam} 🙂")
print("Je gaat onderzoeken wat a en b doen in y = ax + b, in wiskunde én in economie.")
print("Bij keuzevragen typ je 1, 2 of 3. Bij rekenvragen typ je een getal (2,5 mag ook).")
print("Bij elke opgave zie je welke manier van denken (CT-strategie) je oefent.")


# ---------------------------------------------------------------------
#  DEEL A - de richtingscoëfficiënt a
# ---------------------------------------------------------------------

opgave(
    1, "Wat doet a?", "patroonherkenning",
    ["We vergelijken y = 2x + 3 met y = 4x + 3."],
    "VOORSPEL: wat gebeurt er met de grafiek als a van 2 naar 4 gaat?\n"
    "(1) steiler  (2) minder steil  (3) verschuift omhoog",
    KEUZE_1,
    "Een grotere a betekent dat y per stap van x meer stijgt: de grafiek wordt steiler.",
    [
        ("Denkstap 1: bereken y bij y = 2x + 3 als x = 0.", 3,
         "2 · 0 + 3 = 3."),
        ("Denkstap 2: bereken y bij y = 2x + 3 als x = 1.", 5,
         "2 · 1 + 3 = 5."),
        ("Denkstap 3: hoeveel stijgt y bij y = 2x + 3 als x één stap groter wordt?", 2,
         "Van 3 naar 5 is +2. Dat is precies a."),
        ("Denkstap 4: hoeveel stijgt y bij y = 4x + 3 als x één stap groter wordt?", 4,
         "Van 3 naar 7 is +4, ook weer precies a."),
        ("Denkstap 5: welke grafiek stijgt dus sneller per stap?\n(1) y = 2x + 3  (2) y = 4x + 3", KEUZE_2,
         "y = 4x + 3 stijgt per stap 4, dus die is steiler."),
    ],
)
doorvraag(
    "Maak er een regel van: 'Als a groter wordt, dan ...'. Geldt jouw regel ook voor a = 10 en a = 0,5?",
    "Als a groter wordt, stijgt y per stap van x meer, dus wordt de grafiek steiler. "
    "Bij a = 10 heel steil, bij a = 0,5 juist vlak. De regel werkt voor elke a.",
)

opgave(
    "2a", "Kosten van bakkerij De Korrel", "abstractie",
    ["Bakkerij De Korrel heeft totale kosten TK = 2q + 3.",
     "q = aantal broden (× 100), TK = kosten (× 100 euro).",
     "Door duurder meel stijgen de variabele kosten per eenheid van 2 naar 4: TK = 4q + 3."],
    "Hoe verandert de kostenlijn?\n(1) wordt steiler  (2) wordt minder steil  (3) schuift omhoog",
    KEUZE_1,
    "De lijn wordt steiler; het startpunt (de vaste kosten) blijft 3.",
    [
        ("Denkstap 1: welk deel van TK = 2q + 3 verandert als je meer broden bakt?\n"
         "(1) het deel 2q  (2) het getal 3", KEUZE_1,
         "Alleen 2q hangt af van q. De 3 blijft altijd gelijk."),
        ("Denkstap 2: zet TK = 2q + 3 naast y = ax + b. Welke letter hoort bij het getal 2?\n"
         "(1) a  (2) b  (3) x", KEUZE_1,
         "2 staat op de plek van a, de richtingscoëfficiënt."),
        ("Denkstap 3: wat weet je uit opgave 1 over een grotere a?\n"
         "(1) steiler  (2) minder steil  (3) verschuift", KEUZE_1,
         "Grotere a = steilere grafiek. Dat geldt dus ook voor de kostenlijn."),
    ],
)

opgave(
    "2b", "Wat betekent het getal 2?", "abstractie",
    ["Kijk weer naar TK = 2q + 3."],
    "Welk getal stelt de variabele kosten per eenheid voor?\n(1) 2  (2) 3  (3) q",
    KEUZE_1,
    "Het getal 2 (de a) zegt hoeveel de kosten stijgen per extra eenheid: de variabele kosten.",
    [
        ("Denkstap 1: hoeveel stijgen de kosten als q van 1 naar 2 gaat? (in honderden euro)", 2,
         "TK gaat van 5 naar 7, dus +2 per eenheid."),
        ("Denkstap 2: kosten die per eenheid erbij komen heten in economie ...\n"
         "(1) variabele kosten  (2) vaste kosten", KEUZE_1,
         "Kosten die meegroeien met de productie zijn variabele kosten."),
    ],
)
doorvraag(
    "Bedenk zelf een ander bedrijf met een kostenformule van de vorm TK = aq + b. "
    "Wat betekenen a en b bij jouw bedrijf?",
    "Bijvoorbeeld een schoolfeest: TK = 3q + 500, met 3 euro drinken per bezoeker (a, variabel) "
    "en 500 euro zaalhuur (b, vast). Elke kostenformule met deze vorm is wiskundig een lijn y = ax + b.",
)


# ---------------------------------------------------------------------
#  DEEL B - het startgetal b
# ---------------------------------------------------------------------

opgave(
    3, "Wat doet b?", "patroonherkenning",
    ["We veranderen y = 2x + 3 in y = 2x - 1."],
    "VOORSPEL: wat gebeurt er met de grafiek?\n(1) gaat omhoog  (2) gaat omlaag  (3) wordt steiler",
    KEUZE_2,
    "b wordt 4 kleiner, dus de hele grafiek schuift 4 omlaag. De steilheid blijft gelijk.",
    [
        ("Denkstap 1: bereken y bij y = 2x + 3 als x = 0.", 3, "Dat is 3: het startgetal."),
        ("Denkstap 2: bereken y bij y = 2x - 1 als x = 0.", -1, "Dat is -1: het nieuwe startgetal."),
        ("Denkstap 3: is a veranderd?\n(1) ja  (2) nee", KEUZE_2,
         "a is nog steeds 2, dus de steilheid blijft gelijk."),
        ("Denkstap 4: hoeveel lager begint de grafiek nu?", 4,
         "Van 3 naar -1 is 4 omlaag."),
    ],
)

opgave(
    4, "Subsidie voor de bakkerij", "abstractie en terugvertalen naar economie",
    ["De bakkerij krijgt van de gemeente 200 euro subsidie per week op de huur.",
     "Daardoor verandert TK = 2q + 3 in TK = 2q + 1 (× 100 euro)."],
    "Welk soort kosten stelt het getal achter 2q voor?\n"
    "(1) variabele kosten  (2) vaste kosten  (3) aantal broden",
    KEUZE_2,
    "Het startgetal (b) zijn de vaste kosten: wat je ook betaalt als je nul broden bakt.",
    [
        ("Denkstap 1: wat zijn de kosten als de bakkerij nul broden bakt? Vul q = 0 in bij TK = 2q + 1.", 1,
         "TK = 2 · 0 + 1 = 1, dus 100 euro."),
        ("Denkstap 2: kosten die je ook hebt zonder productie heten ...\n"
         "(1) variabele kosten  (2) vaste kosten", KEUZE_2,
         "Kosten die niet afhangen van de productie zijn vaste kosten."),
    ],
)
doorvraag(
    "Opgave 3 en opgave 4 zijn wiskundig dezelfde soort verandering. Wat betekent die verandering "
    "in wiskunde, en wat in economie?",
    "Wiskunde: b wordt kleiner, dus de lijn schuift omlaag en blijft even steil. Economie: de vaste kosten "
    "dalen door de subsidie, terwijl de kosten per brood gelijk blijven.",
)


# ---------------------------------------------------------------------
#  DEEL C - dalende grafieken
# ---------------------------------------------------------------------

opgave(
    5, "Een negatieve a", "logisch redeneren",
    ["Bekijk y = -2x + 4."],
    "VOORSPEL: hoe loopt deze grafiek?\n(1) stijgend  (2) dalend  (3) horizontaal",
    KEUZE_2,
    "Een negatieve a betekent dat y per stap kleiner wordt: de grafiek daalt.",
    [
        ("Denkstap 1: bereken y als x = 0.", 4, "-2 · 0 + 4 = 4."),
        ("Denkstap 2: bereken y als x = 1.", 2, "-2 · 1 + 4 = 2."),
        ("Denkstap 3: wordt y groter of kleiner als x groter wordt?\n(1) groter  (2) kleiner", KEUZE_2,
         "Van 4 naar 2: y wordt kleiner."),
    ],
)
doorvraag(
    "Schrijf een als-dan-regel met drie gevallen: hoe zie je aan a of een grafiek stijgt, daalt of horizontaal loopt?",
    "Als a > 0, dan stijgt de grafiek. Als a < 0, dan daalt hij. Als a = 0, dan loopt hij horizontaal. "
    "Zo'n regel met gevallen kan een computer ook uitvoeren.",
)

opgave(
    "6a", "Energiedrankjes in de kantine", "abstractie en terugvertalen naar economie",
    ["De vraag naar energiedrankjes is q = -2p + 4.",
     "p = prijs in euro, q = gevraagde hoeveelheid (× 100 blikjes per week)."],
    "Waarom loopt deze lijn naar beneden?\n"
    "(1) hogere prijs = minder vraag  (2) hogere prijs = meer vraag  (3) de vraag blijft gelijk",
    KEUZE_1,
    "De a is -2: elke euro duurder kost 200 blikjes vraag. Hogere prijs, minder vraag.",
    [
        ("Denkstap 1: welk getal staat op de plek van a in q = -2p + 4?", -2,
         "a = -2."),
        ("Denkstap 2: wat wist je uit opgave 5 over een negatieve a?\n(1) stijgend  (2) dalend", KEUZE_2,
         "Negatieve a = dalende lijn."),
        ("Denkstap 3: als de prijs 1 euro stijgt, wat gebeurt er met q?\n"
         "(1) q daalt met 2  (2) q stijgt met 2", KEUZE_1,
         "q daalt met 2, dus 200 blikjes minder per week."),
    ],
)

opgave(
    "6b", "Wanneer koopt niemand meer?", "probleemformulering",
    ["Nog steeds q = -2p + 4."],
    "Bij welke prijs (in euro) koopt niemand meer een blikje?",
    2,
    "Bij p = 2 euro is q = 0.",
    [
        ("Denkstap 1: welke waarde heeft q als niemand meer koopt?", 0,
         "Niemand koopt = q is 0."),
        ("Denkstap 2: vul q = 0 in: 0 = -2p + 4. Hoeveel is 2p dan?", 4,
         "Breng -2p naar links: 2p = 4."),
        ("Denkstap 3: hoeveel is p dan?", 2, "4 : 2 = 2."),
    ],
)
doorvraag(
    "Heeft deze formule nog betekenis bij een prijs van 3 euro? Wat zou de computer uitrekenen, "
    "en waarom klopt dat niet met de werkelijkheid?",
    "De computer rekent q = -2 · 3 + 4 = -2 uit. Een negatieve vraag bestaat niet. Een model geldt dus maar "
    "binnen grenzen: hier tussen p = 0 en p = 2. Dat moet je zelf bewaken, de computer doet dat niet.",
)


# ---------------------------------------------------------------------
#  DEEL D - snijpunten: bouw, debug en test je eigen algoritme
# ---------------------------------------------------------------------

totaal += 1
kop(7, "Bouw een stappenplan voor het snijpunt", "algoritmisch denken")
print("Een computer kan alleen een snijpunt vinden als iemand hem precies vertelt hoe.")
print("Zet deze stappen in de goede volgorde:")
print("   A. Vul de gevonden x in één van de formules in om y te vinden.")
print("   B. Stel de twee formules aan elkaar gelijk.")
print("   C. Los de vergelijking op: x-en naar één kant, getallen naar de andere kant.")
print("   D. Controleer: vul x ook in de andere formule in. Krijg je dezelfde y?")

volgorde_goed = False
for poging in range(3):
    v = input("Typ de volgorde, bijvoorbeeld ABCD:\n   > ")
    log("Volgorde stappenplan", v)
    v = re.sub(r"[^A-D]", "", v.upper())   # 'B C A D', 'b,c,a,d', 'B→C→A→D' mag ook
    if v == "BCAD":
        volgorde_goed = True
        break
    if poging == 0:
        print("   🤔 Nog niet. Denkvraag: wat moet je hebben voordat je een vergelijking kunt oplossen?")
    elif poging == 1:
        print("   🤔 Bijna? Denkvraag: kun je y uitrekenen voordat je x weet?")
if volgorde_goed:
    print("   ✅ Goed: B → C → A → D. Dit is een algoritme: vaste stappen die altijd werken.")
    score += 1
else:
    print("   📌 De volgorde is B → C → A → D: gelijkstellen, oplossen, invullen, controleren.")

totaal += 1
kop(8, "Voer je stappenplan uit", "algoritmisch denken")
print("We zoeken het snijpunt van y = 3x + 2 en y = -x + 10. Stap voor stap.")
goed8 = all([
    vraag("Stap B: stel gelijk. Welke vergelijking krijg je?\n"
          "(1) 3x + 2 = -x + 10  (2) 3x + 2 = 0  (3) 3x = -x",
          KEUZE_1, "3x + 2 = -x + 10."),
    vraag("Stap C1: tel aan beide kanten x op. Wat staat er dan?\n"
          "(1) 4x + 2 = 10  (2) 2x + 2 = 10  (3) 4x = 10",
          KEUZE_1, "3x + x = 4x, dus 4x + 2 = 10."),
    vraag("Stap C2: haal aan beide kanten 2 eraf. Hoeveel is 4x?", 8, "4x = 8."),
    vraag("Stap C3: hoeveel is x?", 2, "x = 2."),
])
if goed8:
    score += 1

totaal += 1
kop(9, "Vind y en controleer", "evalueren en testen")
goed9 = all([
    vraag("Stap A: vul x = 2 in bij y = 3x + 2. Hoeveel is y?", 8, "3 · 2 + 2 = 8."),
    vraag("Stap D: controleer met y = -x + 10. Hoeveel is y bij x = 2?", 8,
          "-2 + 10 = 8. Hetzelfde, dus het snijpunt (2, 8) klopt."),
])
if goed9:
    score += 1

totaal += 1
kop("9+", "Spoor de fout op", "debuggen")
print("Een leerling heeft hetzelfde snijpunt uitgerekend, maar komt op x = 4. Bekijk de regels:")
print("   regel 1:  3x + 2 = -x + 10")
print("   regel 2:  2x + 2 = 10")
print("   regel 3:  2x = 8")
print("   regel 4:  x = 4")
goed_debug = all([
    vraag("In welke regel zit de eerste fout? Typ het nummer.", 2,
          "Regel 2 is fout: daar is x afgetrokken in plaats van opgeteld."),
    vraag("Wat had er in regel 2 moeten staan?\n(1) 4x + 2 = 10  (2) 2x + 2 = 10  (3) 3x + 2 = 10",
          KEUZE_1, "-x wegwerken doe je door x op te tellen: 3x + x = 4x."),
])
if goed_debug:
    score += 1

totaal += 1
kop(10, "Test je stappenplan op een lastig geval", "testen en debuggen")
print("Een goed algoritme moet ook werken bij lastige invoer.")
print("Probeer het op y = 3x + 2 en y = 3x - 4.")
goed10 = all([
    vraag("Stap B en C: stel gelijk en haal aan beide kanten 3x weg. Wat blijft er over?\n"
          "(1) 2 = -4  (2) x = 6  (3) 0 = 0",
          KEUZE_1, "3x valt weg en er blijft 2 = -4 over."),
    vraag("Is 2 = -4 waar?\n(1) ja  (2) nee", KEUZE_2,
          "Nee. Er is geen enkele x die dit waar maakt: geen snijpunt."),
    vraag("Waarom? Kijk naar de a van beide lijnen.\n"
          "(1) ze zijn even steil, dus evenwijdig  (2) ze hebben een ander startgetal", KEUZE_1,
          "Beide hebben a = 3: even steil, dus ze lopen evenwijdig en raken elkaar nooit."),
    vraag("Ons stappenplan liep hier vast. Welke stap moet je VOOR stap B toevoegen?\n"
          "(1) controleer of de a's gelijk zijn  (2) teken eerst de grafiek  (3) reken y eerst uit",
          KEUZE_1,
          "Eerst controleren of a₁ = a₂. Zo ja: geen snijpunt (of oneindig veel als ook b₁ = b₂)."),
])
if goed10:
    score += 1


# ---------------------------------------------------------------------
#  De computer voert JOUW stappenplan uit (fase 2 Barendsen & Bruggink)
# ---------------------------------------------------------------------

def snijpunt(a1, b1, a2, b2):
    """Het stappenplan dat je net hebt gebouwd, als code."""
    # Stap 0 (die je bij opgave 10 hebt toegevoegd): zijn de lijnen even steil?
    if a1 == a2:
        if b1 == b2:
            return "oneindig veel snijpunten: het is dezelfde lijn"
        return "geen snijpunt: de lijnen zijn evenwijdig"
    # Stap B + C: a1·x + b1 = a2·x + b2  ->  (a1 - a2)·x = b2 - b1
    x = (b2 - b1) / (a1 - a2)
    # Stap A: x invullen in de eerste formule
    y = a1 * x + b1
    # Stap D: controleren met de tweede formule
    controle = a2 * x + b2
    assert abs(y - controle) < 1e-9, "Controle mislukt!"
    return (round(x, 4), round(y, 4))


print()
print("=" * 66)
print("💻 De computer voert jouw stappenplan uit")
print("=" * 66)
print("Jouw stappenplan staat nu als functie in de code (zoek 'def snijpunt').")
print("Test het zelf: bedenk twee lijnen y = a₁x + b₁ en y = a₂x + b₂.")
print("Probeer ook een lastig geval. Typ 'stop' om verder te gaan.")
for test in range(3):
    invoer = input("\nGeef a₁ b₁ a₂ b₂, gescheiden door spaties (bijv. 3 2 -1 10):\n   > ")
    log("Eigen test snijpunt", invoer)
    if invoer.strip().lower() == "stop":
        break
    delen = [lees_getal(d) for d in invoer.split()]
    if len(delen) != 4 or None in delen:
        print("   ⚠️  Geef precies vier getallen, bijvoorbeeld: 3 2 -1 10")
        continue
    print("   Uitkomst van de computer:", snijpunt(*delen))


# ---------------------------------------------------------------------
#  DEEL E - generaliseren naar de markt
# ---------------------------------------------------------------------

totaal += 1
kop(11, "Marktevenwicht voor tweedehands schoolboeken", "generaliseren")
print("Aanbod: q = 3p + 2.  Vraag: q = -p + 10.")
print("p = prijs in euro, q = hoeveelheid (× 100 boeken).")
goed11 = all([
    vraag("Bij evenwicht zijn aanbod en vraag gelijk. Welke stap van je stappenplan is dat?\n"
          "(1) stap B: gelijkstellen  (2) stap A: invullen  (3) stap D: controleren",
          KEUZE_1, "Evenwicht zoeken = twee formules gelijkstellen = stap B."),
    vraag("Moet je je stappenplan aanpassen voor deze economische vraag?\n"
          "(1) nee, alleen x heet nu p en y heet nu q  (2) ja, er is een nieuw stappenplan nodig",
          KEUZE_1, "Hetzelfde algoritme werkt. Alleen de namen en de betekenis zijn anders."),
])
print("   💻 De computer rekent met jouw stappenplan:", snijpunt(3, 2, -1, 10))
goed11 = all([
    goed11,
    vraag("Wat is dus de evenwichtsprijs in euro?", 2, "p = 2 euro."),
    vraag("Hoeveel boeken worden er verhandeld? (dus niet in honderden)", 800,
          "q = 8, en q is in honderden, dus 800 boeken."),
])
if goed11:
    score += 1
doorvraag(
    "Bij welke andere economische vraag reken je ook een snijpunt van twee lijnen uit?",
    "Bijvoorbeeld het break-evenpunt: waar de totale opbrengst (TO = p·q) gelijk is aan de totale kosten "
    "(TK = aq + b). Hetzelfde stappenplan werkt: gelijkstellen, oplossen, invullen, controleren.",
)


# ---------------------------------------------------------------------
#  Afsluiting en CT-reflectie
# ---------------------------------------------------------------------

print()
print("=" * 66)
print(f"Knap gewerkt, {naam}!")
print(f"Uiteindelijk goed: {score} van {totaal} opgaven.")
print(f"Helemaal zelf, zonder denkstappen: {zelfstandig} keer.")
print("=" * 66)
print("Welke CT-strategie heb jij vandaag het meest gebruikt?")
print("   (1) patroonherkenning  (2) abstractie  (3) algoritmisch denken  (4) debuggen  (5) generaliseren")
keuze = input("   > ")
log("Meest gebruikte CT-strategie", keuze)
voorbeeld = input("Geef één voorbeeld uit deze opdracht waar je die strategie gebruikte:\n   > ")
log("Voorbeeld CT-strategie", voorbeeld)

bestandsnaam = f"ct_antwoorden_{naam.replace(' ', '_')}.txt"
try:
    with open(bestandsnaam, "w", encoding="utf-8") as f:
        f.write(f"CT-uitdaging lineaire grafieken - {naam} - {datetime.datetime.now():%d-%m-%Y %H:%M}\n")
        f.write(f"Score: {score}/{totaal}, zelfstandig: {zelfstandig}\n\n")
        for vraagtekst, antwoord in LOG:
            f.write(f"V: {vraagtekst}\nA: {antwoord}\n\n")
    print(f"\n💾 Je antwoorden zijn opgeslagen in {bestandsnaam}. Lever dit bestand in bij je docent.")
except OSError:
    print("\n⚠️  Opslaan lukte niet. Maak een screenshot van je scherm voor je docent.")
