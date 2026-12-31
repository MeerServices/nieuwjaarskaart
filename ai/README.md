# AI voor de nieuwjaarskaart

Klein tussenstation op Cloudflare Workers AI dat de knop **Verbeter met AI** bedient. Het bewaart niets.

[![Deploy to Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/MeerServices/nieuwjaarskaart/tree/main/ai)

Blijf op het gratis abonnement (Workers Free): is het dagtegoed op, dan stopt de AI tot de volgende dag en komt er geen rekening.
Zet daarna het adres (`https://kaart-ai.<naam>.workers.dev`) in `AI_URL` in `2027/index.html`. Zolang dat leeg is, blijft de knop verborgen.
Draait de kaart ook op een eigen adres, zet dat dan met een komma erbij in `ORIGINS`.

Ook het spel Cupido (`cupido/` in nieuwjaarskaart) gebruikt dit tussenstation, voor de roast. Het krijgt dan alleen namen, het thema en de verstuurde teksten.
