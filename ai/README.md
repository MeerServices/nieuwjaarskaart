# AI voor de nieuwjaarskaart

Klein tussenstation op Cloudflare Workers AI dat de knop **Verbeter met AI** bedient. Het bewaart niets.

[![Deploy to Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/MeerServices/nieuwjaarskaart/tree/main/ai)

Blijf op het gratis abonnement (Workers Free): is het dagtegoed op, dan stopt de AI tot de volgende dag en komt er geen rekening.
Het adres staat in `AI_URL` in `2027/index.html`. Is dat leeg, dan blijft de knop verborgen.
Draait de kaart ook op een eigen adres, zet dat dan met een komma erbij in `ORIGINS`.
