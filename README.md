# Nieuwjaarskaart

Interactieve nieuwjaarskaart met een digitale vuurpijl.

- Kaart 2027: https://meerservices.github.io/nieuwjaarskaart/2027/
- Het hoofdadres stuurt door naar de nieuwste kaart (zie `index.html` in de hoofdmap).

Elk jaar heeft een eigen map. Een persoonlijke kaart (naam, boodschap, afzender) zit gecodeerd in de link achter het #-teken.

## Beheer en opslag

- Beheerpagina: https://meerservices.github.io/nieuwjaarskaart/2027/beheer/ (inloggen met e-mailadres en wachtwoord)
- Scores en verstuurde kaarten staan in Firebase (Firestore). Iedereen kan toevoegen, alleen de beheerder kan lezen en verwijderen.
- Koppelen: vul `2027/firebase-config.js` in, zet de regels uit `firestore.rules` in de Firebase-console en vervang daar het e-mailadres.
