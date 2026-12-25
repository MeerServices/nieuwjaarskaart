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

Voorbeeld: https://meerservices.github.io/nieuwjaarskaart/2027/bedrijf/meerservices/

## Geluid

- Hondenblaf: bewerkt uit "dogbark.wav" van ipears1, [freesound 118072](https://freesound.org/people/ipears1/sounds/118072/), CC0 (via ESC-50).
- Voorleesstemmen: gemaakt met [Piper](https://github.com/rhasspy/piper). Vrouw: nl-mls_5809, op basis van [Multilingual LibriSpeech](https://www.openslr.org/94/), CC BY 4.0. Man: nl-rdh, CC0.
- De uitleg staat per alinea in `2027/stem/`. Verandert de tekst van de uitleg, dan moeten de opnames opnieuw worden gemaakt.
