# salmlevy.github.io

Sitio personal de Simón Levy, Product Manager AI-native. Publicado en Vercel: https://salmlevy.vercel.app (se despliega solo con cada push a main). GitHub Pages redirige ahí

- `build.py` genera la home (`index.html` en español, `en/index.html` en inglés), la página Trabajemos juntos (`trabajemos/` y `en/work-with-me/`), `sitemap.xml`, `robots.txt`, `llms.txt` y las versiones `.webp` de las fotos (con Pillow, solo cuando pesan menos). Edita los textos ahí y corre `python3 build.py`.
- Páginas nuevas (casos, notas): agrega una tupla `(ruta ES, ruta EN, función)` a `PAGES` en `build.py` y entran solas al sitemap con su hreflang.
- Contacto: pon tu email público en `EMAIL` y el CV como `cv-simon-levy.pdf` en la raíz. Si faltan, esos botones no se muestran.
- Analítica: Vercel Web Analytics. Hay que activarla en el panel del proyecto en Vercel (Analytics → Enable). Los clics en enlaces con `data-ev` (LinkedIn, GitHub, email, CV, Trabajemos) se envían como eventos `contacto_*`; los eventos personalizados requieren plan Pro y las visitas no.
- Perfiles: suma X, Substack o YouTube a `PROFILES` para que entren en `sameAs` y en `llms.txt`.
- Fotografías: NASA y SpaceX (NASA Image and Video Library). Raptor 2016: SpaceX, CC0 (Wikimedia Commons). Raptor 1: Brandon De Young, CC BY-SA 4.0 (Wikimedia Commons), recortada. Raptor 3: SpaceX, vía NASA.
- Construido con Claude Code.
