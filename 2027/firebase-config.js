/* Koppeling met Firebase, voor het bewaren van scores en verstuurde kaarten.
 * Deze twee waarden zijn niet geheim: ze staan altijd zichtbaar in een webpagina.
 * De beveiliging zit in firestore.rules en in het wachtwoord van de beheerder.
 * Zolang ze leeg zijn, werkt de kaart gewoon, maar wordt er niets bewaard. */
window.KAART_DB = {
  projectId: "",
  apiKey: ""
};
