"""Genera el sitio estático bilingüe (ES en /, EN en /en/) y la página Trabajemos juntos.

Uso: python3 build.py
Edita los textos en ES y EN más abajo y vuelve a correrlo.
"""
import json
from datetime import date
from html import escape, unescape
from pathlib import Path

SITE = "https://salmlevy.vercel.app"
GITHUB = "https://github.com/salmlevy"
LINKEDIN = "https://www.linkedin.com/in/simonlevym"
REPO = "https://github.com/salmlevy/salmlevy.github.io"
PROFILES = [GITHUB, LINKEDIN]  # suma aquí X, Substack o YouTube cuando existan
EMAIL = ""  # email público; vacío = el botón de email no se muestra
CV = "cv-simon-levy.pdf"  # coloca el PDF en la raíz; si no existe, el botón no se muestra
TODAY = date.today().isoformat()
ROOT = Path(__file__).parent
HAS_CV = (ROOT / CV).exists()

ES = dict(
    lang="es", locale="es_MX", path="/", other_path="/en/", other_label="EN", other_name="English",
    title="Simón Levy · Product Manager AI-native en fintech",
    desc="Simón Levy, Lead Product Manager AI-native en Ciudad de México. Motores de decisión de crédito, agentes de IA en producción y equipos que lanzan 10× más.",
    nav=["Iteraciones", "Proyectos", "Misión", "Contacto"],
    hero_kicker="Product Manager AI-native · Ciudad de México",
    hero_p="Construyo productos que deciden mejor. Ahora, con agentes de IA.",
    hero_alt="Nave espacial tripulada en primer plano, iluminada por el sol contra el negro del espacio",
    intro='Soy Lead Product Manager AI-native en Ciudad de México y llevo agentes de IA a producción en crédito al consumo. <span>Trece años llevando ideas a producción, ocho construyendo producto de software. Hoy la IA está en todo mi ciclo: del discovery a la prueba, del análisis a la decisión.</span>',
    nums=[("~10×", "lo que lanza mi equipo frente a hace dos años, con mejor calidad"),
          ("&lt;10 min", "para decidir un crédito con el motor automatizado; antes, 2 horas"),
          ("−50%", "de first-payment default al año, junto con Data y Riesgos"),
          ("3", "empresas digitales cofundadas")],
    it_h="Tres versiones del mismo motor",
    it_p="El Raptor de SpaceX pasó de una prueba que apenas encendía a 33 motores integrados en un solo sistema. Mi carrera ha seguido la misma curva: encender, dominar la complejidad e integrar.",
    its=[("v1 · 2013 – 2022", "Construir a mano", "Un portafolio de más de 180 proyectos y tres empresas cofundadas: telemedicina, inversión inmobiliaria y creación de empresas digital. Muchas piezas y mucho esfuerzo por cada resultado.", "De 1 mes a 7 días para crear una empresa"),
         ("v2 · 2022 – 2025", "Producto que decide", "De lanzar proyectos a diseñar sistemas: un motor de decisión de crédito e identidad y documentos verificados de forma automática.", "De 2 horas a menos de 10 minutos por decisión"),
         ("v3 · 2025 –", "AI-native", "La IA dentro de todo el ciclo de producto y agentes que hacen trabajo real. Menos piezas, más empuje.", "~10× lo que lanzábamos hace dos años")],
    pr_h="Proyectos",
    pr_p="Primero el resultado. Después, el problema y lo que construí.",
    lab=("Problema", "Qué construí"),
    prs=[("Motor de decisión de crédito",
          "De 2 horas a menos de 10 minutos por decisión, y 50% menos first-payment default al año.",
          "Cada solicitud requería horas de análisis manual y el volumen crecía más rápido que el equipo.",
          "Con fundadores, Data y Riesgos, el primer motor de decisión automatizado del segmento, con KYC y OCR para identidad, domicilio e ingresos. En seis meses pasamos de 0% a 10% de análisis resueltos en tiempo real y casi duplicamos las solicitudes con el mismo equipo de analistas."),
         ("Agentes de IA en producción",
          "Auditoría, llamadas e investigación de incidentes, hechas por agentes.",
          "Auditar cada análisis, verificar referencias e investigar incidentes consumía horas de personas expertas.",
          "Agentes que auditan las etapas del análisis de crédito, un agente de voz que llama a las referencias de los solicitantes y agentes LLM sobre PostgreSQL para forense de incidentes y documentación del ciclo de producto."),
         ("AI SDLC del equipo",
          "~10× lo que el equipo lanzaba hace dos años, con mejor calidad.",
          "El ciclo de producto era el cuello de botella: specs, prototipos y QA tomaban semanas.",
          "IA integrada en discovery, specs y user stories, wireframes y prototipos, casos de prueba, QA y análisis, con una biblioteca de skills propias para cada etapa."),
         ("Esta página",
          "De idea a sitio bilingüe publicado en cuatro iteraciones con Claude Code.",
          "Contar trece años de trayectoria sin sonar a un CV genérico.",
          f'Del primer borrador ilustrado a fotos reales, storytelling por logros, feedback de una comunidad, versión bilingüe y SEO. <a href="{REPO}">Ver el código en GitHub</a>.')],
    tl_h="Trayectoria",
    tl=[("2012 – 2014", "Fundamentos", "Economía y una maestría en finanzas corporativas y derivados: aprender a leer el riesgo antes de construir."),
        ("2013 – 2016", "Estrategia a escala", "Un portafolio de más de 180 proyectos con 4 analistas; más de 40 implementados y reporte mensual al directorio sobre US$35 MM."),
        ("2016 – 2018", "Primer despegue propio", "Cofundé y dirigí una plataforma de telemedicina web y móvil con una aseguradora como socio. Más de 400 pacientes."),
        ("2019 – 2021", "Segundo vuelo", "Cofundé productos de asesoría inmobiliaria internacional para más de 20 inversionistas, con un programa patrimonial de más de US$2 MM."),
        ("2020 – 2022", "Tercer vuelo", "Cofundé una plataforma que llevó la creación de empresas de un mes a siete días, sin papel. Más de 50 empresas en seis meses."),
        ("2022 – 2025", "Decisiones en minutos", "Diseñé y lancé el primer motor de decisión de crédito automatizado del segmento, con mejor detección de fraude."),
        ("2025 – hoy", "Liderar el sistema", "Dueño del roadmap de originación y underwriting y del P&amp;L del análisis de crédito."),
        ("2026", "Producto AI-native", "Agentes en producción y clases para crearlos, profesionalizarlos y dominarlos.")],
    t0_k="T-0 · Diciembre 2026", t0_h="Ignición",
    t0_p="Ya construí agentes que auditan, llaman e investigan. Ahora me formo para crearlos, profesionalizarlos y dominarlos, para que trabajen como un equipo y no como un experimento.",
    t0_alt="Cohete despegando de noche con una columna de fuego intenso",
    nx_h="Hacia dónde voy",
    mission='Misión: <b>que las buenas decisiones lleguen a más personas, más rápido, con personas y agentes construyendo juntos.</b>',
    nx=[("2027", "Dominar agentes", "Diseñar, evaluar y operar sistemas de agentes que hagan trabajo real, con métricas y control humano en cada etapa."),
        ("Después", "Decidir en tiempo real", "Productos donde la mayoría de las decisiones se toman al instante, con mejor riesgo y mejor experiencia a la vez."),
        ("Órbita", "Liderar producto AI-native", "Equipos donde personas y agentes construyen juntos, y donde lanzar 10× más es el punto de partida.")],
    sat_alt="Satélite en primer plano sobre nubes, recién liberado en órbita",
    motor_alt="Tobera de un motor de cohete en primer plano en un banco de pruebas al atardecer",
    end_h="La misión apenas empieza.",
    end_p="Si construyes producto con IA, en fintech o fuera de ella, hablemos.",
    end_alt="Paneles solares de una estación espacial sobre la curvatura de la Tierra",
    credit="Fotografías: NASA y SpaceX · Webb: NASA, ESA, CSA, STScI",
    rimg=[("raptor-2016.jpg","Primer encendido de un motor Raptor en banco de pruebas, de noche, con una llama rosa y naranja","2016 · Primer encendido. Funciona, pero apenas.","SpaceX, CC0"),
          ("raptor-1.jpg","Motor Raptor de primera generación en primer plano, cubierto de cables, tubos y sensores expuestos","2020 · Raptor 1. Potente, con cada pieza a la vista.",'<a href="https://commons.wikimedia.org/wiki/File:SpaceX_sea-level_Raptor_at_Hawthorne_-_1.jpg">Brandon De Young</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, recorte'),
          ("raptor-3.jpg","Base de un propulsor Super Heavy con sus 33 motores integrados bajo una sola estructura limpia","2026 · Raptor 3. 33 motores integrados en un solo sistema.",'SpaceX, vía NASA · <a href="https://www.spacex.com/vehicles/starship/" rel="noopener">Ver los motores Raptor en spacex.com ↗</a>')],
    raptor_alt="Tres motores dibujados de izquierda a derecha, cada uno con menos piezas que el anterior",
    job="Lead Product Manager AI-native",
    hire_path="/trabajemos/", hire_nav="Trabajemos",
    hire_title="Trabajemos juntos · Simón Levy, Product Manager AI-native",
    hire_desc="Simón Levy busca liderar producto AI-native en equipos que ponen agentes de IA a hacer trabajo real. Resultados, CV y contacto directo.",
    hire_h="Trabajemos juntos",
    hire_p="Busco liderar producto AI-native en equipos que ponen agentes y modelos a hacer trabajo real: laboratorios de IA, fintech y startups que construyen en la frontera.",
    hire_what_h="Qué aporto",
    hire_what=[("Agentes en producción", "Llevar agentes de IA de prototipo a producción, con evals, métricas y control humano en cada etapa."),
               ("Productos que deciden", "Motores de decisión de crédito, riesgo, fraude e identidad, con impacto medible en el P&amp;L."),
               ("Equipos AI-native", "Un ciclo de producto con IA de punta a punta que multiplica lo que el equipo lanza.")],
    hire_proof_h="La prueba",
    hire_cta_h="Hablemos",
    hire_cta_p="La forma más rápida de llegar a mí:",
    hire_email="Escríbeme", hire_cv="Descargar CV (PDF)", hire_back="Ver la trayectoria completa",
    hire_li="Escríbeme por LinkedIn",
    faq_h="Preguntas frecuentes",
    faq=[("¿Qué tipo de rol buscas?",
          "Liderar producto AI-native en laboratorios de IA, fintech o startups que construyen en la frontera, en equipos donde agentes y modelos hacen trabajo real."),
         ("¿Qué agentes de IA has llevado a producción?",
          "Agentes que auditan cada etapa del análisis de crédito, un agente de voz que llama a las referencias de los solicitantes y agentes LLM sobre PostgreSQL para forense de incidentes y documentación del ciclo de producto."),
         ("¿Cómo sabes que un agente funciona?",
          "Con evals, métricas por etapa y control humano en cada paso. Un agente pasa de prototipo a producción solo cuando sus resultados se pueden medir."),
         ("¿Qué experiencia tienes en crédito y riesgo?",
          "Diseñé y lancé el primer motor de decisión de crédito automatizado del segmento: de 2 horas a menos de 10 minutos por decisión y 50% menos first-payment default al año. Hoy soy dueño del roadmap de originación y underwriting y del P&amp;L del análisis de crédito."),
         ("¿Dónde estás y en qué idiomas trabajas?",
          "En Ciudad de México. Trabajo en español e inglés.")],
)

EN = dict(
    lang="en", locale="en_US", path="/en/", other_path="/", other_label="ES", other_name="Español",
    title="Simón Levy · AI-native Product Manager in fintech",
    desc="Simón Levy, AI-native Lead Product Manager in Mexico City. Credit decision engines, AI agents in production and teams that ship 10× more.",
    nav=["Iterations", "Projects", "Mission", "Contact"],
    hero_kicker="AI-native Product Manager · Mexico City",
    hero_p="I build products that make better decisions. Now, with AI agents.",
    hero_alt="Close-up of a crewed spacecraft lit by the sun against the black of space",
    intro='I’m an AI-native Lead Product Manager in Mexico City, and I put AI agents into production in consumer credit. <span>Thirteen years taking ideas to production, eight building software products. Today AI runs through my whole cycle: from discovery to testing, from analysis to decision.</span>',
    nums=[("~10×", "what my team ships compared with two years ago, at higher quality"),
          ("&lt;10 min", "to decide on a loan with the automated engine; it used to take 2 hours"),
          ("−50%", "first-payment default per year, together with Data and Risk"),
          ("3", "digital companies co-founded")],
    it_h="Three versions of the same engine",
    it_p="SpaceX’s Raptor went from a test that barely lit to 33 engines integrated into one system. My career has followed the same curve: ignite, master complexity, integrate.",
    its=[("v1 · 2013 – 2022", "Built by hand", "A portfolio of 180+ projects and three co-founded companies: telemedicine, real-estate investment and digital company formation. Many parts and a lot of effort per result.", "Company formation cut from 1 month to 7 days"),
         ("v2 · 2022 – 2025", "Products that decide", "From launching projects to designing systems: a credit decision engine with automated identity and document checks.", "From 2 hours to under 10 minutes per decision"),
         ("v3 · 2025 –", "AI-native", "AI inside the whole product cycle and agents doing real work. Fewer parts, more thrust.", "~10× what we shipped two years ago")],
    pr_h="Projects",
    pr_p="Outcome first. Then the problem and what I built.",
    lab=("Problem", "What I built"),
    prs=[("Credit decision engine",
          "From 2 hours to under 10 minutes per decision, and 50% less first-payment default per year.",
          "Every application needed hours of manual analysis, and volume was growing faster than the team.",
          "With the founders, Data and Risk: the segment’s first automated decision engine, with KYC and OCR for identity, address and income. In six months we went from 0% to 10% of reviews resolved in real time and nearly doubled applications with the same analyst team."),
         ("AI agents in production",
          "Audits, calls and incident investigations, done by agents.",
          "Auditing every review, checking references and investigating incidents took hours of expert time.",
          "Agents that audit each stage of the credit review, a voice agent that calls applicants’ references, and LLM agents over PostgreSQL for incident forensics and product documentation."),
         ("The team’s AI SDLC",
          "~10× what the team shipped two years ago, at higher quality.",
          "The product cycle was the bottleneck: specs, prototypes and QA took weeks.",
          "AI built into discovery, specs and user stories, wireframes and prototypes, test cases, QA and analysis, with a library of custom skills for each stage."),
         ("This website",
          "From idea to a bilingual live site in four iterations with Claude Code.",
          "Telling thirteen years of career without sounding like a generic résumé.",
          f'From a first illustrated draft to real photography, outcome-led storytelling, community feedback, a bilingual version and SEO. <a href="{REPO}">See the code on GitHub</a>.')],
    tl_h="Trajectory",
    tl=[("2012 – 2014", "Foundations", "Economics and a master’s in corporate finance and derivatives: learning to read risk before building."),
        ("2013 – 2016", "Strategy at scale", "A portfolio of 180+ projects with 4 analysts; 40+ implemented and monthly board reporting on a US$35M budget."),
        ("2016 – 2018", "First own launch", "Co-founded and ran a web and mobile telemedicine platform with an insurer as partner. 400+ patients."),
        ("2019 – 2021", "Second flight", "Co-founded international real-estate advisory products for 20+ investors, with a wealth program of over US$2M."),
        ("2020 – 2022", "Third flight", "Co-founded a paperless platform that cut company formation from one month to seven days. 50+ companies in six months."),
        ("2022 – 2025", "Decisions in minutes", "Designed and launched the segment’s first automated credit decision engine, with better fraud detection."),
        ("2025 – now", "Leading the system", "Owner of the origination and underwriting roadmap and of the credit-review P&amp;L."),
        ("2026", "AI-native product", "Agents in production and training to build, professionalize and master them.")],
    t0_k="T-0 · December 2026", t0_h="Ignition",
    t0_p="I’ve already built agents that audit, call and investigate. Now I’m training to build, professionalize and master them, so they work like a team and not like an experiment.",
    t0_alt="Rocket lifting off at night on an intense column of fire",
    nx_h="Where I’m heading",
    mission='Mission: <b>bring good decisions to more people, faster, with people and agents building together.</b>',
    nx=[("2027", "Master agents", "Design, evaluate and run agent systems that do real work, with metrics and human control at every stage."),
        ("Next", "Decide in real time", "Products where most decisions happen instantly, with better risk and a better experience at the same time."),
        ("Orbit", "Lead AI-native product", "Teams where people and agents build together, and shipping 10× more is the starting point.")],
    sat_alt="Close-up of a satellite over clouds, just released into orbit",
    motor_alt="Close-up of a rocket engine nozzle on a test stand at sunset",
    end_h="The mission is just beginning.",
    end_p="If you build products with AI, in fintech or beyond, let’s talk.",
    end_alt="Space station solar arrays over the curve of the Earth",
    credit="Photos: NASA and SpaceX · Webb: NASA, ESA, CSA, STScI",
    rimg=[("raptor-2016.jpg","First firing of a Raptor engine on a test stand at night, with a pink and orange flame","2016 · First firing. It works, barely.","SpaceX, CC0"),
          ("raptor-1.jpg","Close-up of a first-generation Raptor engine covered in exposed cables, pipes and sensors","2020 · Raptor 1. Powerful, with every part exposed.",'<a href="https://commons.wikimedia.org/wiki/File:SpaceX_sea-level_Raptor_at_Hawthorne_-_1.jpg">Brandon De Young</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, cropped'),
          ("raptor-3.jpg","Base of a Super Heavy booster with its 33 engines integrated under one clean structure","2026 · Raptor 3. 33 engines integrated into one system.",'SpaceX, via NASA · <a href="https://www.spacex.com/vehicles/starship/" rel="noopener">See the Raptor engines on spacex.com ↗</a>')],
    raptor_alt="Three engines drawn left to right, each with fewer parts than the last",
    job="AI-native Lead Product Manager",
    hire_path="/en/work-with-me/", hire_nav="Work with me",
    hire_title="Work with me · Simón Levy, AI-native Product Manager",
    hire_desc="Simón Levy is looking to lead AI-native product at teams that put AI agents to do real work. Results, résumé and direct contact.",
    hire_h="Work with me",
    hire_p="I’m looking to lead AI-native product at teams that put agents and models to do real work: AI labs, fintech and startups building at the frontier.",
    hire_what_h="What I bring",
    hire_what=[("Agents in production", "Taking AI agents from prototype to production, with evals, metrics and human control at every stage."),
               ("Products that decide", "Credit, risk, fraud and identity decision engines, with measurable P&amp;L impact."),
               ("AI-native teams", "An end-to-end AI product cycle that multiplies what the team ships.")],
    hire_proof_h="The proof",
    hire_cta_h="Let’s talk",
    hire_cta_p="The fastest ways to reach me:",
    hire_email="Email me", hire_cv="Download résumé (PDF)", hire_back="See the full trajectory",
    hire_li="Message me on LinkedIn",
    faq_h="Frequently asked questions",
    faq=[("What kind of role are you looking for?",
          "Leading AI-native product at AI labs, fintech or startups building at the frontier, on teams where agents and models do real work."),
         ("Which AI agents have you put into production?",
          "Agents that audit each stage of the credit review, a voice agent that calls applicants’ references, and LLM agents over PostgreSQL for incident forensics and product documentation."),
         ("How do you know an agent works?",
          "With evals, per-stage metrics and human control at every step. An agent moves from prototype to production only when its results can be measured."),
         ("What is your experience in credit and risk?",
          "I designed and launched the segment’s first automated credit decision engine: from 2 hours to under 10 minutes per decision and 50% less first-payment default per year. Today I own the origination and underwriting roadmap and the credit-review P&amp;L."),
         ("Where are you based and which languages do you work in?",
          "Mexico City. I work in Spanish and English.")],
)

# Three engine drawings: each version has fewer external parts.
def engine(x, pipes, label):
    p = [f'<g transform="translate({x} 0)">',
         '<rect x="-34" y="20" width="68" height="70" rx="6" fill="#d9dbde"/>',
         '<path d="M-26 90 L26 90 L58 250 Q0 262 -58 250 Z" fill="url(#bell)"/>',
         '<path d="M-26 90 L-58 250 Q-50 252 -44 253 L-18 90Z" fill="#000" opacity=".25"/>',
         '<g class="fl"><path d="M-50 256 Q0 268 50 256 Q30 330 0 380 Q-30 330 -50 256Z" fill="url(#flame)"/></g>']
    for i in range(pipes):
        side = -1 if i % 2 else 1
        o = 8 + (i // 2) * 9
        p.append(f'<path d="M{side*30} {28+o} C{side*(62+o)} {34+o}, {side*(66+o)} {70+o}, {side*(20+o*0.4)} {110+o*1.5}" fill="none" stroke="#9aa0a6" stroke-width="5" stroke-linecap="round"/>')
    for i in range(min(pipes, 6)):
        p.append(f'<circle cx="{-24+i*10}" cy="36" r="3.4" fill="#5b6066"/>')
    p.append(f'<text x="0" y="420" text-anchor="middle">{label}</text></g>')
    return "".join(p)

RAPTOR = ('<svg class="raptor" viewBox="0 0 760 440" role="img" aria-label="{alt}">'
          '<defs><linearGradient id="bell" x1="0" x2="1"><stop offset="0" stop-color="#6f757c"/><stop offset=".45" stop-color="#f2f3f4"/><stop offset="1" stop-color="#8d9399"/></linearGradient>'
          '<linearGradient id="flame" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#9ec8ff"/><stop offset="1" stop-color="#3b7bff" stop-opacity="0"/></linearGradient></defs>'
          + engine(130, 10, "v1") + engine(380, 5, "v2") + engine(630, 0, "v3") + '</svg>')


PERSON = {"@type": "Person", "@id": SITE + "/#simon", "name": "Simón Levy", "alternateName": "Simón Levy Medling",
          "url": SITE + "/", "image": SITE + "/img/og.jpg",
          "address": {"@type": "PostalAddress", "addressLocality": "Ciudad de México", "addressCountry": "MX"},
          "sameAs": PROFILES,
          "knowsAbout": ["AI-native product management", "AI agents", "LLM agents", "Consumer credit", "Credit decisioning",
                         "Underwriting", "Fintech", "KYC", "Product discovery", "AI SDLC"],
          "knowsLanguage": ["es", "en"]}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Simón Levy",
           "inLanguage": ["es", "en"], "publisher": {"@id": SITE + "/#simon"}}


def rel(path):
    """Prefijo relativo a la raíz para una página servida en `path`."""
    return "../" * (path.count("/") - 1)


# Fotos que rotan en la portada después de la nave (NASA; Webb: NASA, ESA, CSA, STScI).
SKY = {
    "cielo": ["astronauta.jpg", "webb.jpg", "hubble.jpg", "cubesats.jpg", "caminata.jpg", "estacion.jpg", "hubble-paneles.jpg"],
    "motor": ["sls-motores.jpg", "rs25.jpg"],
    "despegue": ["artemis-1.jpg", "falcon-noche.jpg", "artemis-plataforma.jpg", "crew-9.jpg", "artemis-humo.jpg"],
    "satelite": ["dragon.jpg", "cygnus-tierra.jpg", "dragon-ventana.jpg", "cygnus-brazo.jpg"],
    "orbita": ["aurora-verde.jpg", "amanecer.jpg", "aurora-curva.jpg", "horizonte.jpg", "aurora.jpg"],
}


def pic(name):
    """Usa la versión WebP de una foto si build.py la generó (solo cuando pesa menos)."""
    w = name.rsplit(".", 1)[0] + ".webp"
    return w if (ROOT / "img" / w).exists() else name


def track(ev):
    return f' data-ev="{ev}"'


def head(t, path, es, en, title, desc, ld, og_type="profile", preload=None):
    url = SITE + path
    pre = rel(path)
    pl = f'<link rel="preload" as="image" href="{pre}img/{preload}" fetchpriority="high">\n' if preload else ""
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Sitio personal minimalista en negro con fotografías espaciales en primer plano. Cuenta una carrera de producto como iteraciones de un motor de cohete, con proyectos que muestran resultado, problema y solución, una línea de tiempo y la misión. Parecido a un portafolio o a un sitio de lanzamientos espaciales.">
<meta name="description" content="{escape(desc)}">
<meta name="author" content="Simón Levy">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#000000">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es" href="{SITE}{es}">
<link rel="alternate" hreflang="en" href="{SITE}{en}">
<link rel="alternate" hreflang="x-default" href="{SITE}{es}">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Simón Levy">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Simón Levy, Product Manager AI-native">
<meta property="profile:first_name" content="Simón">
<meta property="profile:last_name" content="Levy">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="twitter:image" content="{SITE}/img/og.jpg">
{pl}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@300;400;500&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
:root{{color-scheme:dark;--bg:#000;--ink:#f5f5f5;--dim:#8b8f95;--soft:#c9cbce;--line:#1f2124;--hot:#ff5a1f}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-behavior:smooth;scroll-padding-top:64px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Barlow,"Helvetica Neue",Arial,sans-serif;overflow-x:clip}}
h1,h2,h3,p,dl,dd{{margin:0}}
h1,h2{{font-weight:300;line-height:1.05;letter-spacing:-.01em}}
h2{{font-size:clamp(34px,4.4vw,56px)}}
img{{display:block;max-width:100%;height:auto}}
a{{color:inherit}}
:focus-visible{{outline:2px solid var(--hot);outline-offset:3px}}
.pad{{padding-inline:max(6vw,16px)}}
.wrap{{max-width:1240px;margin-inline:auto}}
.sec{{padding-block:clamp(80px,12vw,160px)}}
.lead{{color:var(--dim);font-size:clamp(18px,1.8vw,21px);max-width:34em;margin-top:18px}}

nav{{position:fixed;inset:0 0 auto;z-index:5;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:6px max(6vw,16px);background:#000c;backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);font-size:15px;transition:transform .4s}}
nav a{{text-decoration:none;color:#d9dadc}}nav a:hover{{color:#fff}}
nav .l{{display:flex;gap:22px;align-items:center}}
nav .lang{{border:1px solid #ffffff60;padding:10px 14px}}
nav a{{min-height:44px;display:inline-flex;align-items:center}}
.skip{{position:absolute;left:16px;top:-60px;z-index:9;background:#fff;color:#000;padding:10px 16px}}.skip:focus{{top:12px}}
@media(max-width:760px){{nav .l a:not(.lang){{display:none}}}}

.shot{{position:relative;min-height:100svh;display:grid;align-items:end;overflow:hidden;isolation:isolate}}
.shot>img{{position:absolute;inset:-8% 0;width:100%;height:116%;object-fit:cover;z-index:-2;will-change:transform}}
.shot::after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(transparent 22%,#000000c7 50%,#000 86%)}}
.shot .t{{text-shadow:0 1px 14px #000c}}
.shot .t{{padding-block:0 clamp(48px,10vh,110px);width:100%}}

#top{{align-items:center}}
#top::after{{background:linear-gradient(90deg,#000 0,#0000 55%)}}
#top>img{{object-position:72% 50%}}
[data-sky] img{{transition:opacity 2.6s cubic-bezier(.4,0,.2,1),scale 9s cubic-bezier(.2,.6,.3,1)}}[data-sky] img.off{{opacity:0;scale:1.035}}[data-sky]:not(.shot){{position:relative}}[data-sky]:not(.shot) img{{position:relative}}[data-sky]:not(.shot) img+img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
#top small{{color:var(--soft);font-size:16px;display:block;margin-bottom:14px}}
#top h1{{font-size:clamp(52px,8.5vw,128px)}}
#top p{{font-size:clamp(18px,2vw,24px);color:#d9dadc;margin-top:18px;max-width:22em}}
.cta{{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}}
.cta a{{display:inline-flex;align-items:center;min-height:46px;padding:0 22px;border:1px solid #ffffffb0;text-decoration:none;font-size:15px;transition:background .25s,color .25s}}
.cta a:hover{{background:#fff;color:#000}}
.cta a:first-child{{background:#fff;color:#000}}
@media(min-width:1200px){{#top::after{{background:linear-gradient(90deg,#000 0,#000 40%,#0000 70%)}}#top>img{{left:auto;width:66%}}#top .wrap>*{{max-width:44%}}}}
@media(max-width:1199px){{#top{{align-items:end}}#top>img{{inset:0 0 auto 0;height:62%;object-position:62% 45%}}#top::after{{background:linear-gradient(transparent 30%,#000 58%)}}}}

.intro p.big{{font-size:clamp(28px,3.6vw,46px);font-weight:300;line-height:1.2;max-width:24em}}
.intro p.big span{{color:var(--dim)}}
.nums{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));gap:40px 24px;margin-top:clamp(56px,8vw,100px);border-top:1px solid var(--line);padding-top:32px}}
.nums b{{display:block;font-weight:300;font-size:clamp(44px,5vw,68px);line-height:1;white-space:nowrap}}
.nums span{{display:block;color:var(--dim);font-size:15px;margin-top:10px;max-width:16em}}

.its{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:0;margin-top:clamp(40px,6vw,72px)}}
.its figure{{margin:0 0 24px;overflow:hidden}}
.its figure img{{width:100%;aspect-ratio:4/5;object-fit:cover;transition:transform 1.2s ease}}
.its article:hover figure img{{transform:scale(1.04)}}
.its figcaption{{font-size:15px;color:var(--soft);margin-top:10px}}
.its figcaption small{{display:block;font-size:13px;color:var(--dim);margin-top:2px}}
.its figcaption a{{color:var(--soft);text-underline-offset:3px;display:inline-block;padding-block:6px}}
.its figcaption a:hover{{color:var(--ink)}}
.its article{{padding:28px 28px 32px 0;border-bottom:1px solid var(--line)}}
.its article+article{{padding-left:28px;border-left:1px solid var(--line)}}
.its i,.nx i{{font-style:normal;color:var(--dim);font-size:15px}}
.its h3,.nx h3{{font-weight:400;font-size:26px;line-height:1.15;margin:12px 0}}
.its p,.nx p{{color:var(--soft)}}
.its strong{{display:block;font-weight:400;color:var(--ink);margin-top:18px;padding-top:14px;border-top:1px solid var(--line)}}
.its article:last-child h3,.its article:last-child strong{{color:var(--hot)}}
@media(max-width:900px){{.its article+article{{padding-left:0;border-left:0}}}}

.prs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin-top:clamp(40px,6vw,72px)}}
.prs article{{background:var(--bg);padding:clamp(24px,3vw,40px)}}
.prs h3{{font-weight:500;font-size:16px;color:var(--dim)}}
.prs .res{{font-size:clamp(24px,2.4vw,30px);font-weight:300;line-height:1.2;margin:10px 0 24px}}
.prs dl{{display:grid;grid-template-columns:8em minmax(0,1fr);gap:10px 20px}}
.prs dt{{color:var(--dim);font-size:15px;padding-top:2px}}
.prs dd{{color:var(--soft)}}
@media(max-width:520px){{.prs dl{{grid-template-columns:1fr}}.prs dd{{margin-bottom:8px}}}}

.split{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(32px,6vw,100px)}}
.split figure{{margin:0;position:sticky;top:90px;align-self:start}}
.split figure img{{width:100%;aspect-ratio:4/5;object-fit:cover}}
ol{{list-style:none;margin:40px 0 0;padding:0}}
li{{display:grid;grid-template-columns:7.5em minmax(0,1fr);gap:4px 24px;padding:22px 0;border-top:1px solid var(--line)}}
li time{{color:var(--dim);font-size:15px;padding-top:3px}}
li h3{{font-weight:500;font-size:19px;line-height:1.3}}
li p{{grid-column:2;color:var(--soft);margin-top:4px}}
li:last-child time,li:last-child h3{{color:var(--hot)}}
@media(max-width:820px){{.split{{grid-template-columns:1fr}}.split figure{{position:static}}.split figure img{{aspect-ratio:16/11}}}}
@media(max-width:520px){{li{{grid-template-columns:1fr}}li p{{grid-column:1}}}}

#ignicion>img{{object-position:50% 65%}}
#ignicion .wrap>*{{max-width:760px}}
#ignicion small{{color:#ffb39b;font-size:16px;display:block}}
#ignicion h2{{font-size:clamp(40px,6vw,80px);margin:10px 0 20px}}
#ignicion p{{font-size:clamp(18px,1.8vw,21px);color:#e2e3e5;max-width:32em}}

.satw{{margin-bottom:clamp(40px,6vw,72px);overflow:hidden}}.sat{{width:100%;aspect-ratio:21/9;object-fit:cover;object-position:50% 40%}}
@media(max-width:700px){{.sat{{aspect-ratio:4/3}}}}
.mission{{font-size:clamp(22px,2.4vw,30px);font-weight:300;line-height:1.3;color:var(--dim);margin:20px 0 clamp(40px,5vw,60px);max-width:24em}}
.mission b{{font-weight:300;color:var(--ink)}}
.nx{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));border-top:1px solid var(--line)}}
.nx div{{padding:28px 28px 32px 0;border-bottom:1px solid var(--line)}}
.nx div+div{{padding-left:28px;border-left:1px solid var(--line)}}
@media(max-width:900px){{.nx div+div{{padding-left:0;border-left:0}}}}

.hire{{padding-top:clamp(120px,16vw,200px)}}
.hire h1{{font-weight:300;font-size:clamp(48px,7vw,96px);line-height:1.05}}
.hire h2{{font-size:clamp(28px,3vw,40px);margin-top:clamp(64px,9vw,120px)}}
.hire .cta a:first-child{{background:var(--hot);border-color:var(--hot);color:#000}}
.faq{{margin-top:32px;border-top:1px solid var(--line);max-width:52em}}
.faq div{{padding:24px 0;border-bottom:1px solid var(--line)}}
.faq h3{{font-weight:400;font-size:21px;line-height:1.3}}
.faq p{{color:var(--soft);margin-top:8px}}
.hire .back{{display:inline-block;margin-top:clamp(48px,7vw,80px);color:var(--soft);text-underline-offset:4px;padding-block:12px}}

#contacto{{min-height:90svh}}
#contacto>img{{object-position:40% 50%}}
#contacto h2{{font-size:clamp(40px,7vw,96px);max-width:11em}}
#contacto p{{font-size:clamp(18px,1.8vw,21px);color:#e2e3e5;margin-top:18px}}

footer{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px 32px;padding-block:36px;color:var(--dim);font-size:14px;border-top:1px solid var(--line)}}
footer a{{text-decoration:none}}

.js .rv{{opacity:.45;transform:translateY(18px);transition:opacity .8s ease,transform .8s ease}}
.js .rv.in{{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}[data-sky] img{{transition:none!important;scale:1!important}}.its figure img{{transition:none}}.js .rv{{opacity:1;transform:none;transition:none}}}}
</style>
<script>if(location.hostname.endsWith('github.io'))location.replace('https://salmlevy.vercel.app'+location.pathname+location.hash);document.documentElement.classList.add('js')</script>
</head>
"""


def top(t, path, other_path):
    """Enlace de salto y barra de navegación. En la home las secciones son anclas; fuera de ella, enlaces a la home."""
    pre = rel(path)
    home = "" if path == t["path"] else pre + t["path"].lstrip("/")
    ids = ["iteraciones", "proyectos", "mision", "contacto"]
    links = "".join(f'<a href="{home}#{i}">{n}</a>' for i, n in zip(ids, t["nav"]))
    links += f'<a href="{pre}{t["hire_path"].lstrip("/")}">{t["hire_nav"]}</a>'
    o = "en" if t["lang"] == "es" else "es"
    return f"""<body>
<a class="skip" href="#contenido">{'Saltar al contenido' if t['lang']=='es' else 'Skip to content'}</a>
<nav aria-label="{'Secciones' if t['lang']=='es' else 'Sections'}"><a href="{home}#top">Simón Levy</a><div class="l">{links}<a class="lang" href="{pre}{other_path.lstrip('/')}" hreflang="{o}" lang="{o}" title="{t['other_name']}">{t['other_label']}</a></div></nav>
"""


def foot(t, extra_js=""):
    """Pie, analítica de Vercel y eventos de clic en enlaces de contacto (data-ev)."""
    return f"""<footer class="pad">
  <span>© {date.today().year} Simón Levy · Ciudad de México</span>
  <span>{t['credit']}</span>
</footer>

<script>
window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};
document.addEventListener('click',e=>{{const a=e.target.closest('[data-ev]');if(a)va('event',{{name:'contacto_'+a.dataset.ev,data:{{page:location.pathname}}}})}});
{extra_js}
</script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
"""


def contact_links(t, pre, hire_first=False, li_label="LinkedIn"):
    out = []
    if hire_first:
        out.append(f'<a href="{pre}{t["hire_path"].lstrip("/")}"{track("hire")}>{t["hire_nav"]}</a>')
    if EMAIL:
        out.append(f'<a href="mailto:{EMAIL}"{track("email")}>{t["hire_email"]}</a>')
    if HAS_CV and not hire_first:
        out.append(f'<a href="{pre}{CV}"{track("cv")}>{t["hire_cv"]}</a>')
    out.append(f'<a href="{LINKEDIN}" rel="me"{track("linkedin")}>{li_label}</a>')
    out.append(f'<a href="{GITHUB}" rel="me"{track("github")}>GitHub</a>')
    return '<div class="cta">' + "".join(out) + "</div>"


def page(t):
    path = t["path"]
    url = SITE + path
    ld = {"@context": "https://schema.org", "@graph": [
        dict(PERSON, jobTitle=t["job"]), WEBSITE,
        {"@type": "ProfilePage", "@id": url + "#page", "url": url, "name": t["title"], "description": t["desc"],
         "inLanguage": t["lang"], "dateModified": TODAY, "isPartOf": {"@id": SITE + "/#site"},
         "mainEntity": {"@id": SITE + "/#simon"}},
    ]}
    pre = rel(path)
    img = lambda n: f"{pre}img/{pic(n)}"
    sky = lambda k: json.dumps([img(f"{k}/{n}") for n in SKY[k]])
    nums = "".join(f'<div class="rv"><b>{a}</b><span>{b}</span></div>' for a, b in t["nums"])
    its = "".join(f'<article class="rv"><figure><img src="{img(ri[0])}" alt="{ri[1]}" width="800" height="1000" loading="lazy"><figcaption>{ri[2]} <small>{ri[3]}</small></figcaption></figure><i>{k}</i><h3>{h}</h3><p>{p}</p><strong>{r}</strong></article>' for (k, h, p, r), ri in zip(t["its"], t["rimg"]))
    prs = "".join(
        f'<article class="rv"><h3>{h}</h3><p class="res">{r}</p><dl><dt>{t["lab"][0]}</dt><dd>{pb}</dd><dt>{t["lab"][1]}</dt><dd>{b}</dd></dl></article>'
        for h, r, pb, b in t["prs"])
    tl = "".join(f'<li class="rv"><time>{y}</time><h3>{h}</h3><p>{p}</p></li>' for y, h, p in t["tl"])
    nx = "".join(f'<div class="rv"><i>{k}</i><h3>{h}</h3><p>{p}</p></div>' for k, h, p in t["nx"])
    return head(t, path, ES["path"], EN["path"], t["title"], t["desc"], ld, preload=pic("nave.jpg")) + top(t, path, t["other_path"]) + f"""

<header class="shot" id="top" data-sky='{sky("cielo")}'>
  <img src="{img('nave.jpg')}" alt="{t['hero_alt']}" width="1920" height="1078" fetchpriority="high">
  <div class="t pad"><div class="wrap">
    <small>{t['hero_kicker']}</small>
    <h1>Simón Levy</h1>
    <p>{t['hero_p']}</p>
    {contact_links(t, pre)}
  </div></div>
</header>

<main id="contenido">
<section class="intro sec pad" aria-label="{t['nav'][0]}">
  <div class="wrap">
    <p class="big rv">{t['intro']}</p>
    <div class="nums">{nums}</div>
  </div>
</section>

<section class="sec pad" id="iteraciones">
  <div class="wrap">
    <h2 class="rv">{t['it_h']}</h2>
    <p class="lead rv">{t['it_p']}</p>
    <div class="its">{its}</div>
  </div>
</section>

<section class="sec pad" id="proyectos" style="padding-top:0">
  <div class="wrap">
    <h2 class="rv">{t['pr_h']}</h2>
    <p class="lead rv">{t['pr_p']}</p>
    <div class="prs">{prs}</div>
  </div>
</section>

<section class="pad" id="trayectoria" style="padding-bottom:clamp(80px,12vw,160px)">
  <div class="wrap split">
    <figure data-sky='{sky("motor")}'><img src="{img('motor.jpg')}" alt="{t['motor_alt']}" width="600" height="867" loading="lazy"></figure>
    <div><h2 class="rv">{t['tl_h']}</h2><ol>{tl}</ol></div>
  </div>
</section>

<section class="shot" id="ignicion" data-sky='{sky("despegue")}'>
  <img src="{img('despegue.jpg')}" alt="{t['t0_alt']}" width="1080" height="1360" loading="lazy">
  <div class="t pad"><div class="wrap">
    <small>{t['t0_k']}</small>
    <h2>{t['t0_h']}</h2>
    <p>{t['t0_p']}</p>
  </div></div>
</section>

<section class="sec pad" id="mision">
  <div class="wrap">
    <div class="satw rv" data-sky='{sky("satelite")}'><img class="sat" src="{img('satelite.jpg')}" alt="{t['sat_alt']}" width="1000" height="1250" loading="lazy"></div>
    <h2 class="rv">{t['nx_h']}</h2>
    <p class="mission rv">{t['mission']}</p>
    <div class="nx">{nx}</div>
  </div>
</section>

<section class="shot" id="contacto" data-sky='{sky("orbita")}'>
  <img src="{img('orbita.jpg')}" alt="{t['end_alt']}" width="1600" height="1067" loading="lazy">
  <div class="t pad"><div class="wrap">
    <h2>{t['end_h']}</h2>
    <p>{t['end_p']}</p>
    {contact_links(t, pre, hire_first=True)}
  </div></div>
</section>
</main>
""" + foot(t, PAGE_JS)


PAGE_JS = """{
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const shots=[...document.querySelectorAll('.shot:not(#top)')];
let tick=false;
const par=()=>{tick=false;const h=innerHeight;for(const sh of shots){const r=sh.getBoundingClientRect();if(r.bottom<0||r.top>h)continue;const p=(r.top+r.height/2-h/2)/h;for(const im of sh.querySelectorAll(':scope>img'))im.style.transform=`translateY(${(p*-6).toFixed(2)}%)`}};
// Fotos que rotan: la nueva aparece encima con un fundido lento y la anterior se apaga cuando ya no se ve; cambia cada 6 s, solo mientras la sección está en pantalla.
if(!still)document.querySelectorAll('[data-sky]').forEach(box=>{const list=JSON.parse(box.dataset.sky),base=box.querySelector('img'),ims=[base],shot=box.classList.contains('shot');let cur=0,z=1,busy=false,seen=false,timer=0;
const get=async n=>{if(ims[n])return ims[n];const im=base.cloneNode();im.removeAttribute('fetchpriority');im.removeAttribute('loading');im.src=list[n-1];im.alt='';im.setAttribute('aria-hidden','true');im.classList.add('off');await im.decode();ims[n]=im;base.after(im);return im};
const next=async()=>{if(busy||!seen||document.hidden)return;busy=true;const n=(cur+1)%(list.length+1);try{const im=await get(n),prev=ims[cur];
if(shot){const all=box.querySelectorAll(':scope>img');all[all.length-1].after(im)}else im.style.zIndex=++z;
im.style.transform=prev.style.transform;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
im.classList.remove('off');cur=n;setTimeout(()=>{prev.classList.add('off')},2800);get((n+1)%(list.length+1)).catch(()=>{})}catch(e){}busy=false};
new IntersectionObserver(es=>{seen=es[0].isIntersecting;if(seen&&!timer){get(1).catch(()=>{});timer=setTimeout(()=>{next();timer=setInterval(next,6000)},2500)}}).observe(box)});
if(!still){addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(par)}},{passive:true});par()}
}"""


def hire_page(t):
    """Página "Trabajemos juntos": qué busco, qué aporto, la prueba y contacto directo."""
    path = t["hire_path"]
    other = EN["hire_path"] if t["lang"] == "es" else ES["hire_path"]
    url = SITE + path
    pre = rel(path)
    ld = {"@context": "https://schema.org", "@graph": [
        dict(PERSON, jobTitle=t["job"]), WEBSITE,
        {"@type": "ContactPage", "@id": url + "#page", "url": url, "name": t["hire_title"], "description": t["hire_desc"],
         "inLanguage": t["lang"], "dateModified": TODAY, "isPartOf": {"@id": SITE + "/#site"},
         "about": {"@id": SITE + "/#simon"}},
        {"@type": "FAQPage", "@id": url + "#faq", "url": url, "inLanguage": t["lang"],
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": unescape(a)}} for q, a in t["faq"]]},
    ]}
    faq = "".join(f'<div><h3>{q}</h3><p>{a}</p></div>' for q, a in t["faq"])
    what ="".join(f'<div><i>{i + 1:02d}</i><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(t["hire_what"]))
    nums = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t["nums"])
    tt = dict(t, other_path=other)
    return head(t, path, ES["hire_path"], EN["hire_path"], t["hire_title"], t["hire_desc"], ld, og_type="website") + top(tt, path, other) + f"""
<main id="contenido" class="hire sec pad"><div class="wrap">
  <h1>{t['hire_h']}</h1>
  <p class="lead">{t['hire_p']}</p>
  {contact_links(t, pre, li_label=t['hire_li'])}

  <h2>{t['hire_what_h']}</h2>
  <div class="nx" style="margin-top:32px">{what}</div>

  <h2>{t['hire_proof_h']}</h2>
  <div class="nums intro" style="margin-top:32px">{nums}</div>

  <h2>{t['faq_h']}</h2>
  <div class="faq">{faq}</div>

  <h2>{t['hire_cta_h']}</h2>
  <p class="lead">{t['hire_cta_p']}</p>
  {contact_links(t, pre, li_label=t['hire_li'])}

  <a class="back" href="{pre}{t['path'].lstrip('/')}#proyectos">{t['hire_back']} →</a>
</div></main>
""" + foot(t)


def make_webp():
    """Genera img/*.webp a partir de los JPG solo si pesa menos; og.jpg se queda en JPG para redes."""
    try:
        from PIL import Image
    except ImportError:
        print("Pillow no está instalado: se omiten las versiones WebP")
        return
    for jpg in sorted((ROOT / "img").rglob("*.jpg")):
        if jpg.name == "og.jpg":
            continue
        webp = jpg.with_suffix(".webp")
        if webp.exists() and webp.stat().st_mtime >= jpg.stat().st_mtime:
            continue
        Image.open(jpg).save(webp, "WEBP", quality=80, method=6)
        if webp.stat().st_size >= jpg.stat().st_size:
            webp.unlink()


def write(path, html):
    out = ROOT / path.lstrip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


make_webp()
# Cada entrada es (ruta ES, ruta EN, generador). Casos y notas futuras se suman aquí y entran solas al sitemap.
PAGES = [(ES["path"], EN["path"], page), (ES["hire_path"], EN["hire_path"], hire_page)]
for es, en, gen in PAGES:
    write(es, gen(ES))
    write(en, gen(EN))

(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
urls = []
for es, en, _ in PAGES:
    alts = (f'<xhtml:link rel="alternate" hreflang="es" href="{SITE}{es}"/>'
            f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>'
            f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{es}"/>')
    urls += [f'<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod>{alts}</url>\n' for p in (es, en)]
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "".join(urls) + '</urlset>\n')

(ROOT / "llms.txt").write_text(f"""# Simón Levy

> AI-native Lead Product Manager in Mexico City. I put AI agents to make and audit decisions in production, in consumer credit: a credit decision engine that cut each decision from 2 hours to under 10 minutes, about 50% less first-payment default per year, and a team that ships about 10x what it did two years ago.

Focus: AI agents in production (credit-review audit agents, a voice agent that calls references, LLM agents over PostgreSQL for incident forensics), evals, AI-native product management and credit decisioning (underwriting, KYC, fraud).

## Pages

- [Home (English)]({SITE}{EN['path']}): career, projects with outcomes, trajectory and mission
- [Inicio (español)]({SITE}{ES['path']}): the same site in Spanish
- [Work with me]({SITE}{EN['hire_path']}): what I bring, proof, FAQ and direct contact
- [Trabajemos juntos (español)]({SITE}{ES['hire_path']}): the same page in Spanish

## Profiles

""" + "".join(f"- {p}\n" for p in PROFILES), encoding="utf-8")
print("ok")
