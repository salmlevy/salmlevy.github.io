# salmlevy.github.io

Sitio personal de Simón Levy, Product Manager AI-native. Publicado en Vercel: https://salmlevy.vercel.app (se despliega solo con cada push a main). GitHub Pages redirige ahí

- `build.py` genera la home (`index.html` en español, `en/index.html` en inglés), la página Trabajemos juntos (`trabajemos/` y `en/work-with-me/`), `sitemap.xml`, `robots.txt`, `llms.txt` y las versiones `.webp` de las fotos (con Pillow, solo cuando pesan menos). Edita los textos ahí y corre `python3 build.py`.
- Páginas nuevas (casos, notas): agrega una tupla `(ruta ES, ruta EN, función)` a `PAGES` en `build.py` y entran solas al sitemap con su hreflang.
- Contacto: pon tu email público en `EMAIL` y el CV como `cv-simon-levy.pdf` en la raíz. Si faltan, esos botones no se muestran.
- Analítica: Vercel Web Analytics. Hay que activarla en el panel del proyecto en Vercel (Analytics → Enable). Los clics en enlaces con `data-ev` (LinkedIn, GitHub, email, CV, Trabajemos) se envían como eventos `contacto_*`; los eventos personalizados requieren plan Pro y las visitas no.
- Perfiles: suma X, Substack o YouTube a `PROFILES` para que entren en `sameAs` y en `llms.txt`.
- Fotografías: NASA y SpaceX (NASA Image and Video Library). Raptor 2016: SpaceX, CC0 (Wikimedia Commons). Raptor 1: Brandon De Young, CC BY-SA 4.0 (Wikimedia Commons), recortada. Raptor 3: SpaceX, vía NASA.
- Construido con Claude Code.

Portada rotativa (`img/cielo/`, cada 7 s, se detiene con "reducir movimiento"): fotos de NASA de dominio público
(iss042e283178, iss054e022823, iss072e352045, iss073e0850593, s125e009990, sts061-99-002) y la imagen
"Cosmic Cliffs" del telescopio James Webb (NASA, ESA, CSA, STScI). Recortadas y oscurecidas a la izquierda para el contraste del texto.

Las demás secciones también rotan (`img/motor/`, `img/despegue/`, `img/satelite/`, `img/orbita/`, solo mientras se ven).
Fotos de NASA de dominio público: MAF_20230921_CS2_4EnginesInstalled_02, KSC-20210612-PH-CSH01_0088 (motores RS-25);
NHQ202211160009, NHQ202211160002, NHQ202211160031 (Artemis I), KSC-20230314-PH-KNO07_0013 (CRS-27), NHQ202409280012 (Crew-9);
iss073e0000706, iss073e0734903 (Dragon), iss074e0458270, iss075e0189563 (Cygnus);
iss072e159172, iss066e146457, iss023e058455 (auroras), iss040e080833, iss061e123824 (horizonte desde la estación).
