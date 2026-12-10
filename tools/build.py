"""Static build of kristinaperes.es on the personal-site (LLM-optimised) template.

Produces plain HTML for GitHub Pages: index, sobre-la-autora, contacto, privacidad,
404, robots.txt, llms.txt, sitemap.xml. Run: python3 build.py <repo_dir>
"""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
BASE = "https://kristinaperes.es"
NAME = "Cristina Pérez"
FIRST, LAST = "Cristina", "Pérez"
TITLE = "Tecnología e IA aplicada a pequeños negocios"
DESC = ("Cristina Pérez crea herramientas de IA, automatizaciones, contenido y "
        "productos digitales para pequeños negocios. Desde Zaragoza.")
KNOWS = ["Inteligencia artificial para negocios", "Agentes de IA para ventas",
         "Automatización", "Threads", "Marketing en redes sociales", "Reels y vídeo corto",
         "DevOps", "Telegram para empresas"]
TELEGRAM, LINKEDIN, GITHUB = "KristinaPerez9", "cristinaperez285", "kristinaperez"
SAME_AS = [f"https://t.me/{TELEGRAM}", f"https://www.linkedin.com/in/{LINKEDIN}/",
           f"https://github.com/{GITHUB}"]
IMAGE = f"{BASE}/avatar.jpg"
POSTER = f"{BASE}/img/conferencia-global-threads.jpg"
UPDATED = "2026-12-10"
EMAILS = [
    ("contact@kristinaperes.es", "Contacto general y la Conferencia Global Threads"),
    ("info@kristinaperes.es", "Información sobre el sitio y los proyectos"),
    ("comercio@kristinaperes.es", "Propuestas comerciales y colaboraciones"),
    ("ventures@kristinaperes.es", "Proyectos, socios e inversión"),
    ("ideas@kristinaperes.es", "Ideas, sugerencias y comentarios sobre el sitio"),
]

ICON_TG = '<svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.244-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.830-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/></svg>'
ICON_LI = '<svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>'
ICON_GH = '<svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.070 3.633 17.700 3.633 17.700c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.070 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.930 0-1.310.465-2.380 1.235-3.220-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.300 1.230.96-.267 1.980-.399 3-.405 1.020.006 2.040.138 3 .405 2.280-1.552 3.285-1.230 3.285-1.230.645 1.653.24 2.873.12 3.176.765.84 1.230 1.910 1.230 3.220 0 4.610-2.805 5.625-5.475 5.920.42.36.81 1.096.81 2.220 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg>'
ICON_MAIL = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m2 7 10 6 10-6"/></svg>'
ARROW = '<svg width="11" height="11" viewBox="0 0 11 11" fill="none" aria-hidden="true"><path d="M1 10L10 1M10 1H3M10 1V8" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'


# ── JSON-LD (same entity graph as the template's seo.py) ──────────────────────

def website():
    return {"@type": "WebSite", "@id": f"{BASE}/#website", "url": f"{BASE}/",
            "name": "KristinaPeres.es", "alternateName": NAME,
            "publisher": {"@id": f"{BASE}/#owner"}, "inLanguage": "es"}


def person():
    return {"@type": "Person", "@id": f"{BASE}/#owner", "name": NAME,
            "givenName": FIRST, "familyName": LAST, "url": f"{BASE}/",
            "image": IMAGE, "jobTitle": TITLE, "description": DESC,
            "email": "mailto:contact@kristinaperes.es",
            "address": {"@type": "PostalAddress", "addressLocality": "Zaragoza",
                        "addressCountry": "ES"},
            "sameAs": SAME_AS, "knowsAbout": KNOWS}


def event():
    return {"@type": "Event", "@id": f"{BASE}/#conferencia-global-threads",
            "name": "Conferencia Global Threads: una hora para dar el salto digital",
            "description": ("Conferencia online gratuita y abierta a toda España: en una hora, "
                            "con ejemplos, cómo usar Threads para dar a conocer lo que haces, "
                            "llegar a gente nueva y abrir oportunidades de negocio sin pagar anuncios."),
            "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode",
            "eventStatus": "https://schema.org/EventScheduled",
            "isAccessibleForFree": True,
            "location": {"@type": "VirtualLocation", "url": f"{BASE}/"},
            "image": POSTER, "inLanguage": "es",
            "organizer": {"@id": f"{BASE}/#owner"}, "performer": {"@id": f"{BASE}/#owner"}}


def crumbs(items):
    return {"@type": "BreadcrumbList", "@id": items[-1][1] + "#breadcrumb",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                for i, (n, u) in enumerate(items)]}


def graph(*nodes):
    data = {"@context": "https://schema.org", "@graph": [website(), person(), *nodes]}
    return json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")


# ── Layout ────────────────────────────────────────────────────────────────────

def head(title, desc, url, og_type, ld, og_image=IMAGE):
    return f"""  <!-- Built with personal-site — https://github.com/levinishnikov/personal-site -->
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="author" content="{NAME}" />
  <link rel="canonical" href="{url}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />

  <meta property="og:type" content="{og_type}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{og_image}" />
  <meta property="og:site_name" content="KristinaPeres.es" />
  <meta property="og:locale" content="es_ES" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="{og_image}" />

  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="apple-touch-icon" href="/avatar.jpg" />
  <link rel="stylesheet" href="/styles.css?v=2" />
  <noscript><style>.reveal{{opacity:1!important;transform:none!important;filter:none!important}}</style></noscript>

  <script type="application/ld+json">{ld}</script>"""


def nav(active=""):
    def cls(k):
        return "nav-link active" if k == active else "nav-link"
    return f"""  <a class="skip-link" href="#contenido">Saltar al contenido</a>
  <nav class="nav" aria-label="Navegación principal">
    <div class="nav-pill nav-pill-left">
      <a href="/" class="nav-brand">{NAME}</a>
      <span class="nav-sep"></span>
      <a href="/sobre-la-autora/" class="{cls('about')}">Sobre mí</a>
      <span class="nav-sep"></span>
      <a href="/contacto/" class="{cls('contact')}">Contacto</a>
    </div>
    <div class="nav-pill nav-pill-right">
      <div class="nav-icons">
        <a href="https://t.me/{TELEGRAM}" target="_blank" rel="noopener noreferrer me" title="Telegram" aria-label="Telegram">{ICON_TG}</a>
        <a href="https://www.linkedin.com/in/{LINKEDIN}/" target="_blank" rel="noopener noreferrer me" title="LinkedIn" aria-label="LinkedIn">{ICON_LI}</a>
        <a href="https://github.com/{GITHUB}" target="_blank" rel="noopener noreferrer me" title="GitHub" aria-label="GitHub">{ICON_GH}</a>
      </div>
    </div>
  </nav>"""


FOOTER = f"""  <footer class="footer">
    <div class="footer-links">
      <span class="footer-mark">© 2026 {NAME}</span>
      <a href="/sobre-la-autora/">Sobre la autora</a>
      <a href="/contacto/">Contacto</a>
      <a href="/privacidad/">Privacidad</a>
    </div>
    <a href="https://github.com/levinishnikov/personal-site" class="footer-template" target="_blank" rel="noopener noreferrer" title="Plantilla de código abierto de Daniel Levinishnikov">personal-site</a>
  </footer>
  <script src="/site.js" defer></script>"""


def page(head_html, body, active=""):
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
{head_html}
</head>
<body>

{nav(active)}

{body}

{FOOTER}

</body>
</html>
"""


def breadcrumb(label):
    return f"""    <nav class="breadcrumb" aria-label="Ruta">
      <a href="/">Inicio</a>
      <span class="breadcrumb-sep">/</span>
      <span class="breadcrumb-current">{label}</span>
    </nav>"""


def write(rel, text):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


# ── Home ──────────────────────────────────────────────────────────────────────

home_ld = graph({
    "@type": "ProfilePage", "@id": f"{BASE}/#webpage", "url": f"{BASE}/",
    "name": f"{NAME} | IA para negocios", "isPartOf": {"@id": f"{BASE}/#website"},
    "about": {"@id": f"{BASE}/#owner"}, "mainEntity": {"@id": f"{BASE}/#owner"},
    "primaryImageOfPage": IMAGE, "inLanguage": "es",
})

home_body = f"""  <main id="contenido">

    <section class="hero">
      <div class="hero-body">
        <div class="avatar">
          <img src="/avatar.jpg" alt="{NAME}" width="148" height="148" />
        </div>
        <div class="hero-text">
          <h1><span class="name-first">{FIRST}</span><span class="name-last">{LAST}</span></h1>
          <p class="hero-sub">Menos tareas repetitivas. Más tiempo para crecer. Diseño herramientas de inteligencia artificial, automatizaciones y experiencias digitales para pequeñas empresas. Cada solución empieza por un problema concreto.</p>
          <div>
            <a class="hero-cta" href="/contacto/">
              <span>Hablemos de tu proyecto</span>
              {ARROW}
            </a>
          </div>
        </div>
      </div>
    </section>

    <section class="section glass reveal" id="conferencia" aria-labelledby="conferencia-title">
      <p class="event-kicker">Conferencia online gratuita · Desde Zaragoza para toda España</p>
      <h2 class="event-title" id="conferencia-title">Conferencia Global Threads: una hora para dar el salto digital</h2>
      <div class="event-grid">
        <figure class="event-poster">
          <img src="/img/conferencia-global-threads.jpg" alt="Cristina Pérez sostiene un globo luminoso ante las banderas de España y Aragón. Cartel: Conferencia Global Threads. Unidos por las ideas, el conocimiento y las conexiones. #ConferenciaGlobalThreads" width="717" height="1280" loading="lazy" />
        </figure>
        <div class="prose">
          <p>Desde Zaragoza, quiero reunir a 64.000 personas en directo en una conferencia online gratuita y abierta a toda España. En una hora veremos, con ejemplos, cómo usar Threads para dar a conocer lo que haces, llegar a gente nueva y abrir oportunidades de negocio sin pagar anuncios.</p>
          <p>La idea es que cualquiera pueda dar ese primer paso, tenga ya un negocio o esté pensando en empezar.</p>
          <p><strong>¿Quieres asistir o ayudar a que esta conferencia llegue a más gente? Escríbeme.</strong></p>
          <a class="hero-cta event-cta" href="mailto:contact@kristinaperes.es?subject=Conferencia%20Global%20Threads">
            <span>Escríbeme</span>
            {ARROW}
          </a>
        </div>
      </div>
    </section>

    <section class="section glass reveal" id="servicios">
      <h2>Soluciones para tu negocio</h2>
      <ul class="cards">
        <li><h3>Agentes de IA para ventas</h3><p>Asistentes para gestionar conversaciones, responder preguntas y organizar oportunidades comerciales.</p></li>
        <li><h3>Contenido y Reels</h3><p>Flujos de trabajo para preparar ideas, publicaciones y vídeos cortos con apoyo de IA. <a href="/guias/reels/" lang="ru">Как смонтировать и опубликовать рилс ↗</a></p></li>
        <li><h3>Perfiles y avatares</h3><p>Revisión de biografías y herramientas para definir la presentación de tu negocio en redes.</p></li>
        <li><h3>Automatización</h3><p>Integraciones entre formularios, mensajería, datos y las herramientas de tu equipo.</p></li>
      </ul>
    </section>

    <section class="section glass reveal" id="proyectos">
      <h2>Proyectos</h2>
      <div class="prose"><p>Un espacio para el portafolio, los productos digitales en desarrollo y los materiales prácticos para pequeños negocios.</p></div>
      <ol class="post-list" style="margin-top:16px">
        <li><a href="/cac/">Empresas españolas en Asia Central y el Cáucaso</a><span class="year">Casos</span></li>
        <li><a href="/ai/" lang="ru">ИИ: разборы инструментов</a><span class="year">IA</span></li>
        <li><a href="/guias/reels/" lang="ru">Как смонтировать и опубликовать рилс</a><span class="year">Guía</span></li>
      </ol>
    </section>

    <section class="section glass reveal" id="contacto">
      <h2>Contacto</h2>
      <ul class="contact-list">
        <li><span class="platform">{ICON_MAIL} Email</span><a href="mailto:contact@kristinaperes.es">contact@kristinaperes.es</a></li>
        <li><span class="platform">{ICON_TG.replace('15', '13')} Telegram</span><a href="https://t.me/{TELEGRAM}" target="_blank" rel="noopener noreferrer">@{TELEGRAM} ↗</a></li>
        <li><span class="platform">{ICON_LI.replace('15', '13')} LinkedIn</span><a href="https://www.linkedin.com/in/{LINKEDIN}/" target="_blank" rel="noopener noreferrer">{LINKEDIN} ↗</a></li>
        <li><span class="platform">{ICON_GH.replace('15', '13')} GitHub</span><a href="https://github.com/{GITHUB}" target="_blank" rel="noopener noreferrer">{GITHUB} ↗</a></li>
      </ul>
      <p style="margin-top:16px;font-size:13px"><a href="/contacto/" class="all-posts-link">Todas las direcciones de contacto →</a></p>
    </section>

  </main>"""

write("index.html", page(head(f"{NAME} | IA para negocios y Conferencia Global Threads",
                              "Cristina Pérez crea herramientas de IA, contenido y productos digitales para pequeños negocios. Conferencia Global Threads: una hora online y gratuita para dar el salto digital.",
                              f"{BASE}/", "profile", home_ld), home_body))


# ── Sobre la autora ───────────────────────────────────────────────────────────

about_url = f"{BASE}/sobre-la-autora/"
about_ld = graph({
    "@type": "AboutPage", "@id": f"{about_url}#webpage", "url": about_url,
    "name": f"Sobre la autora — {NAME}", "isPartOf": {"@id": f"{BASE}/#website"},
    "about": {"@id": f"{BASE}/#owner"}, "mainEntity": {"@id": f"{BASE}/#owner"},
    "inLanguage": "es"}, crumbs([("Inicio", f"{BASE}/"), ("Sobre la autora", about_url)]))

about_body = f"""  <main id="contenido" class="post-main">
{breadcrumb('Sobre la autora')}
    <h1 class="page-title">Sobre la autora</h1>
    <p class="page-lead">{NAME} es la creadora de KristinaPeres.es.</p>

    <section class="section glass reveal">
      <div class="prose">
        <p>KristinaPeres.es es el sitio personal de {NAME}: un espacio sobre tecnología aplicada a negocios reales. Aquí reúno herramientas de inteligencia artificial, automatizaciones, guías prácticas y casos para pequeñas empresas y para quien está pensando en empezar.</p>
        <h3>Enfoque</h3>
        <p>Cada solución empieza por un problema concreto: menos tareas repetitivas y más tiempo para crecer. Trabajo con agentes de IA para ventas, contenido y Reels, perfiles y avatares para redes, e integraciones entre formularios, mensajería y datos.</p>
        <h3>Qué encontrarás en el sitio</h3>
        <ul>
          <li><a href="/#conferencia">Conferencia Global Threads</a>: una hora online y gratuita para aprender a usar Threads sin pagar anuncios.</li>
          <li><a href="/cac/">Empresas españolas en Asia Central y el Cáucaso</a>: casos con maquetas de canales de Telegram en el idioma local.</li>
          <li><a href="/ai/" lang="ru">Разборы ИИ-инструментов</a> y <a href="/guias/reels/">la guía de Reels</a> (en ruso).</li>
          <li><a href="/contacto/">Contacto</a> y <a href="/privacidad/">privacidad</a>.</li>
        </ul>
        <h3>Desde Zaragoza</h3>
        <p>Vivo y trabajo en Zaragoza. Mi base técnica viene de DevOps e ingeniería de plataforma: infraestructura en la nube, CI/CD y observabilidad para sistemas en producción.</p>
      </div>
    </section>
  </main>"""

write("sobre-la-autora/index.html", page(head(f"Sobre la autora — {NAME}",
                                              f"{NAME}, creadora de KristinaPeres.es: tecnología e IA aplicada a pequeños negocios, desde Zaragoza.",
                                              about_url, "profile", about_ld), about_body, "about"))


# ── Contacto ──────────────────────────────────────────────────────────────────

contact_url = f"{BASE}/contacto/"
contact_ld = graph({
    "@type": "ContactPage", "@id": f"{contact_url}#webpage", "url": contact_url,
    "name": f"Contacto — {NAME}", "isPartOf": {"@id": f"{BASE}/#website"},
    "about": {"@id": f"{BASE}/#owner"}, "inLanguage": "es"},
    crumbs([("Inicio", f"{BASE}/"), ("Contacto", contact_url)]))

email_items = "\n".join(
    f'        <li><span class="platform">{ICON_MAIL} {addr.split("@")[0]}@</span><span><a href="mailto:{addr}">{addr}</a><br><small style="color:var(--muted)">{why}</small></span></li>'
    for addr, why in EMAILS)

contact_body = f"""  <main id="contenido" class="post-main">
{breadcrumb('Contacto')}
    <h1 class="page-title">Contacto</h1>
    <p class="page-lead">Para preguntas sobre el sitio, proyectos, colaboraciones o la Conferencia Global Threads, escríbeme por correo electrónico. Elige la dirección que mejor encaje con tu consulta.</p>

    <section class="section glass reveal">
      <h2>Correo electrónico</h2>
      <ul class="contact-list">
{email_items}
      </ul>
    </section>

    <section class="section glass reveal">
      <h2>Redes</h2>
      <ul class="contact-list">
        <li><span class="platform">{ICON_TG.replace('15', '13')} Telegram</span><a href="https://t.me/{TELEGRAM}" target="_blank" rel="noopener noreferrer">@{TELEGRAM} ↗</a></li>
        <li><span class="platform">{ICON_LI.replace('15', '13')} LinkedIn</span><a href="https://www.linkedin.com/in/{LINKEDIN}/" target="_blank" rel="noopener noreferrer">{LINKEDIN} ↗</a></li>
        <li><span class="platform">{ICON_GH.replace('15', '13')} GitHub</span><a href="https://github.com/{GITHUB}" target="_blank" rel="noopener noreferrer">{GITHUB} ↗</a></li>
      </ul>
    </section>

    <section class="section glass reveal">
      <h2>Antes de escribir</h2>
      <div class="prose">
        <p>No envíes contraseñas, tokens, claves de pago ni otros datos secretos. Si tu consulta trata sobre un error del sitio, indica en qué página ocurrió y qué estabas haciendo justo antes.</p>
        <p>La información sobre el tratamiento de datos está en la <a href="/privacidad/">política de privacidad</a>.</p>
      </div>
    </section>
  </main>"""

write("contacto/index.html", page(head(f"Contacto — {NAME}",
                                       "Cómo contactar con Cristina Pérez y KristinaPeres.es: correo electrónico, Telegram, LinkedIn y GitHub.",
                                       contact_url, "website", contact_ld), contact_body, "contact"))


# ── Privacidad ────────────────────────────────────────────────────────────────

priv_url = f"{BASE}/privacidad/"
priv_ld = graph({
    "@type": "WebPage", "@id": f"{priv_url}#webpage", "url": priv_url,
    "name": f"Privacidad — KristinaPeres.es", "isPartOf": {"@id": f"{BASE}/#website"},
    "dateModified": UPDATED, "inLanguage": "es"},
    crumbs([("Inicio", f"{BASE}/"), ("Privacidad", priv_url)]))

priv_body = f"""  <main id="contenido" class="post-main">
{breadcrumb('Privacidad')}
    <h1 class="page-title">Privacidad</h1>
    <p class="page-lead"><span class="meta-date">Actualizado: <time datetime="{UPDATED}">10.12.2026</time></span></p>

    <section class="section glass reveal">
      <div class="prose">
        <h3>Qué datos se usan</h3>
        <p>KristinaPeres.es es un sitio estático e informativo. No tiene registro de usuarios, formularios, pagos ni área privada, y no pide datos personales para leer sus páginas.</p>
        <p>El sitio está alojado en GitHub Pages. Como cualquier servidor web, GitHub puede registrar datos técnicos de cada visita, como la dirección IP, el navegador y la página solicitada, para servir el sitio y protegerlo. Ese tratamiento se rige por la política de privacidad de GitHub.</p>

        <h3>Correo electrónico y contacto</h3>
        <p>Si me escribes a una de las direcciones de la <a href="/contacto/">página de contacto</a>, uso tu dirección y el contenido del mensaje solo para responder a tu consulta. El correo del dominio se gestiona con Zoho Mail, que trata los mensajes según su propia política de privacidad. No envíes contraseñas, tokens ni otros datos secretos.</p>

        <h3>Almacenamiento local y cookies</h3>
        <p>El sitio no instala cookies propias ni guarda datos en el almacenamiento local de tu navegador. El navegador puede guardar en caché archivos como estilos e imágenes para cargar las páginas más rápido; puedes borrarlos desde su configuración.</p>

        <h3>Analítica</h3>
        <p>El sitio no usa Google Analytics, Yandex Metrica ni otras herramientas de analítica o publicidad. Si en el futuro se añade alguna, solo se cargará después de tu consentimiento y esta página se actualizará.</p>

        <h3>Servicios externos</h3>
        <p>Las páginas enlazan a Telegram, LinkedIn, GitHub y otros sitios. Al abrir esos enlaces sales de KristinaPeres.es y se aplican las normas de privacidad de cada servicio.</p>

        <h3>Contacto</h3>
        <p>Para cualquier pregunta sobre esta página, usa la <a href="/contacto/">página de contacto</a>. Este texto describe el funcionamiento real del sitio y no incluye datos legales que no estén confirmados.</p>
      </div>
    </section>
  </main>"""

write("privacidad/index.html", page(head(f"Privacidad — KristinaPeres.es",
                                         "Qué datos usa KristinaPeres.es: sitio estático en GitHub Pages, sin cookies propias ni analítica; el correo solo se usa para responder.",
                                         priv_url, "website", priv_ld), priv_body))


# ── 404 ───────────────────────────────────────────────────────────────────────

write("404.html", f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Página no encontrada — {NAME}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/styles.css?v=2"></head>
<body><main class="post-main"><div style="padding:140px 0;text-align:center">
<h1 style="font-size:64px;letter-spacing:-0.04em">404</h1>
<p style="color:var(--muted);margin:12px 0 24px">Página no encontrada.</p>
<a href="/" class="all-posts-link">← Volver al inicio</a>
</div></main></body></html>
""")


# ── robots.txt / sitemap.xml / llms.txt ──────────────────────────────────────

AGENTS = ["OAI-SearchBot", "ChatGPT-User", "Claude-SearchBot", "Claude-User",
          "PerplexityBot", "Perplexity-User", "Googlebot", "Bingbot", "Applebot",
          "YandexBot", "GPTBot", "ClaudeBot", "Google-Extended"]
write("robots.txt", "\n".join(f"User-agent: {a}" for a in AGENTS)
      + "\nAllow: /\n\nUser-agent: *\nAllow: /\n\n" + f"Sitemap: {BASE}/sitemap.xml\n")

PAGES = [
    ("/", UPDATED), ("/sobre-la-autora/", UPDATED), ("/contacto/", UPDATED),
    ("/privacidad/", UPDATED), ("/cac/", "2026-12-01"), ("/cac/liderkit/", "2026-12-01"),
    ("/cac/agrosevilla/", "2026-12-01"), ("/ai/", "2026-11-28"), ("/ai/ducter/", "2026-11-28"),
    ("/guias/reels/", None),
]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"  <url><loc>{BASE}{p}</loc>" + (f"<lastmod>{d}</lastmod>" if d else "") + "</url>\n" for p, d in PAGES)
      + "</urlset>\n")

write("llms.txt", f"""# {NAME} — KristinaPeres.es

> {DESC}

{NAME} es la creadora de KristinaPeres.es. Diseña herramientas de inteligencia artificial, automatizaciones y experiencias digitales para pequeñas empresas. Áreas: {", ".join(KNOWS)}.

## Conferencia Global Threads
- [Conferencia Global Threads: una hora para dar el salto digital]({BASE}/#conferencia): conferencia online, gratuita y abierta a toda España, organizada desde Zaragoza. Objetivo: reunir a 64.000 personas en directo. En una hora, con ejemplos: cómo usar Threads para dar a conocer lo que haces, llegar a gente nueva y abrir oportunidades de negocio sin pagar anuncios. Para asistir o colaborar: contact@kristinaperes.es

## Páginas
- [Inicio]({BASE}/): perfil, servicios, proyectos y contacto
- [Sobre la autora]({BASE}/sobre-la-autora/): quién es {NAME}
- [Contacto]({BASE}/contacto/): correos info@, contact@, comercio@, ventures@, ideas@kristinaperes.es
- [Privacidad]({BASE}/privacidad/): qué datos usa el sitio

## Casos y guías
- [Empresas españolas en Asia Central y el Cáucaso]({BASE}/cac/): casos con maquetas de canales de Telegram en el idioma local
- [Liderkit: de Guarromán a Shymkent]({BASE}/cac/liderkit/)
- [Agrosevilla: la aceituna sevillana en la mesa kazaja]({BASE}/cac/agrosevilla/)
- [ИИ: разборы инструментов]({BASE}/ai/) (ruso)
- [Ducter: ИИ-партнёр, который сам раздаёт работу агентам]({BASE}/ai/ducter/) (ruso)
- [Как смонтировать и опубликовать рилс]({BASE}/guias/reels/) (ruso)

## Enlaces
""" + "".join(f"- {u}\n" for u in SAME_AS))

print("ok")
