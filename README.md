# Nieuwjaarskaart

Interactieve nieuwjaarskaart met een digitale vuurpijl.

- Kaart 2027: https://meerservices.github.io/nieuwjaarskaart/2027/
- Het hoofdadres stuurt door naar de nieuwste kaart (zie `index.html` in de hoofdmap).

Elk jaar heeft een eigen map. Een persoonlijke kaart (naam, boodschap, afzender) zit gecodeerd in de link achter het #-teken.

Namen, boodschappen en scores worden niet bewaard. Alleen een gesproken wens en maximaal drie foto's staan versleuteld in Firestore (`opnames`); de sleutel zit in de link. De foto's zitten samen in een document. De regels staan in `firestore.rules`.

## Bedrijfskaart

Een map `2027/bedrijf/<naam>/` met:

- `kaart.json`: naam, kleur, kleur2, boodschap, van. Met `site` erbij linkt het eindscherm naar het bedrijf in plaats van naar MeerServices.
- `logo.png` (volledig logo) en `merk.png` (alleen het beeldmerk, voor achter het vliegtuig), allebei met doorzichtige achtergrond.
- `index.html` en `voorbeeld.jpg`: het adres dat je deelt, met het voorbeeld voor WhatsApp.

Winactie (antwoord en win): zet `prijs` in `kaart.json`, zie `voorbeeld-feestwinkel` (WhatsApp, `app` met landnummer) en `voorbeeld-lunchroom` (e-mail, `mail`). `waarde` is de totale waarde van alle prijzen. Na de datum `tot` verdwijnt de knop vanzelf. Met `voorbeeld: true` wordt er niets verstuurd en staat er een label op de kaart; haal dat weg voor een echte klant. Deelnames gaan rechtstreeks naar het bedrijf en worden hier niet bewaard.

Voorbeeld: https://meerservices.github.io/nieuwjaarskaart/2027/bedrijf/meerservices/

## Geluid

- Hondenblaf: bewerkt uit "dogbark.wav" van ipears1, [freesound 118072](https://freesound.org/people/ipears1/sounds/118072/), CC0 (via ESC-50).
- Achtergrondmuziek: zelf gemaakt met `bronnen/muziek.py`. De melodieën zijn rechtenvrij: Jingle Bells (J.L. Pierpont, 1857), We wish you a merry Christmas en Auld Lang Syne (traditioneel).
- Voorleesstemmen: gemaakt met [Piper](https://github.com/rhasspy/piper). Vrouw: nl-mls_5809, op basis van [Multilingual LibriSpeech](https://www.openslr.org/94/), CC BY 4.0. Man: nl-rdh, CC0.
- De uitleg staat per alinea in `2027/stem/`. Verandert de tekst van de uitleg, dan moeten de opnames opnieuw worden gemaakt.

## Cupido

Los groepsspel in `cupido/`: richt je telefoon op iemand en schiet een pijl met een mening, of speel Truth or Dare. De maker van de groep kiest spel en thema. Adres: https://meerservices.github.io/nieuwjaarskaart/cupido/

De telefoons praten met elkaar via openbare MQTT-testservers (EMQX, HiveMQ, shiftr.io en Eclipse). Naam, pasfoto, boodschap en afgeronde plek zijn versleuteld met de groepscode; er wordt niets bewaard.

De uitleg wordt voorgelezen met opnames in `cupido/stem/` (gemaakt met Piper via `bronnen/cupido-stem.py`). Vrouwenstem: mls_5809, op basis van Multilingual LibriSpeech, CC BY 4.0 (openslr.org/94). Mannenstem: rdh, CC0. Verandert de uitleg, maak de opnames dan opnieuw en verhoog `?v=` in `cupido/index.html`.

Pasfoto's worden op het toestel zelf bewerkt. De achtergrond verwijderen gaat met `cupido/model/u2netp.onnx` (U²-Net, Apache 2.0, via het project rembg) en ONNX Runtime Web (MIT, geladen via jsDelivr). Controleren zonder eigen foto kan met `cupido/?proef`.

De roast wordt voorgelezen met dezelfde stemmen, maar dan live op het toestel (`cupido/spraak/`), omdat de tekst elke keer nieuw is. `werker.js` zet tekst om in klanken met [piper-wasm](https://github.com/diffusion-studio/piper-wasm) (MIT; bevat [espeak-ng](https://github.com/espeak-ng/espeak-ng), GPL-3.0, alleen de Nederlandse gegevens) en maakt daar geluid van met onnxruntime-web. `f.stem` (mls_5809, CC BY 4.0) en `m.stem` (rdh, CC0) zijn de Piper-stemmen, naar 8 bits ingepakt met `bronnen/cupido-spraak-pak.py`. Wijzigt een `.stem`, verhoog dan `?v=` in `werker.js`.
