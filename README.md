# Prijzenlab

Twee vakoverstijgende lessen over vraag, aanbod en prijzen, met computational thinking (VOS5, Master Leraar Economie, HvA).

- **Les 1 · Promptlab** (geschiedenis + Nederlands): leerlingen bouwen in zeven fasen een prompt over voedselprijzen in de Tweede Wereldoorlog.
- **Les 2 · Lineaire grafieken** (wiskunde + economie): leerlingen ontdekken wat a en b doen in y = ax + b, passen dat toe op kosten en vraag, en bouwen een snijpunt-algoritme dat de computer uitvoert.

De app is één bestand (`index.html`) en werkt zonder server, zonder AI en zonder accounts. Alles blijft in de browser van de leerling. Aan het eind van elke les kopieert de leerling een verslag om in te leveren.

## Marktlab (3 havo/vwo)

In de map `marktlab` staat een tweede app: **Marktlab**, over vraag, aanbod en marktevenwicht voor 3 havo/vwo. Vijf onderdelen: theorie (maximale vraag, maximale betalingsbereidheid, minimale leveringsbereidheid, markten en goederen, stand van de lijn) en de vier stappenplannen (tabel, tekenen, evenwicht, verschuivingen), met het frietvoorbeeld.

- Link: `https://mmaker-hue.github.io/Prijzenlab/marktlab/`
- Ook installeerbaar als app op iPhone en Android.

## Online zetten met GitHub Pages

1. Ga naar github.com en klik op **New repository**. Geef hem een naam, bijvoorbeeld `prijzenlab`, en kies **Public**.
2. Klik op **uploading an existing file** en sleep **alle bestanden** uit de map `prijzenlab` erin (dus ook de iconen, `manifest.webmanifest` en `sw.js`; zonder die bestanden is de app niet te installeren). Klik op **Commit changes**.
3. Ga naar **Settings → Pages**. Kies bij *Source* **Deploy from a branch**, branch **main**, map **/ (root)**, en klik op **Save**.
4. Na ongeveer een minuut staat de app op: `https://mmaker-hue.github.io/Prijzenlab/`

Directe links per les:

- Les 1: `https://mmaker-hue.github.io/Prijzenlab/#les1`
- Les 2: `https://mmaker-hue.github.io/Prijzenlab/#les2`

## Installeren als app op een telefoon

Staat de app op GitHub Pages, dan kunnen leerlingen hem installeren. Hij krijgt dan een eigen icoon op het beginscherm, opent schermvullend en werkt ook zonder internet.

- **Android (Chrome):** open de link en tik op **Installeer de app** bovenaan het startscherm. Of: menu (drie puntjes) → **App installeren**.
- **iPhone/iPad (Safari):** open de link in Safari, tik op het deelicoon (vierkant met pijl omhoog) en kies **Zet op beginscherm**.

Pas je later `index.html` aan? Verhoog dan in `sw.js` het nummer bij `VERSIE` (bijv. `prijzenlab-v2`), zodat geïnstalleerde apps de nieuwe versie ophalen.

## Lokaal gebruiken

Dubbelklik op `index.html`. De app opent in je browser en werkt ook offline (alleen het lettertype heeft internet nodig).

## Bestanden

| Bestand | Wat |
| --- | --- |
| `index.html` | De complete app (les 1 en les 2) |
| `manifest.webmanifest` | Naam, kleuren en iconen van de app |
| `sw.js` | Zorgt dat de app offline werkt en installeerbaar is |
| `icon-*.png`, `apple-touch-icon.png` | App-iconen |
| `les2_python_versie.py` | De oorspronkelijke Python-versie van les 2, voor in Thonny of IDLE |
| `README.md` | Deze uitleg |
