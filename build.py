#!/usr/bin/env python3
"""Genera public/{index,es/index,privacidad}.html. Todo el contenido está aquí: editar y correr `python3 build.py`."""
import html.parser
import json
import pathlib

ROOT = pathlib.Path(__file__).parent / "public"
SITE = "https://redondolab.dev"
EMAIL = "credondocr@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/credondocr/"
GITHUB = "https://github.com/credondocr"
NAME = "César Redondo Arrieta"
TITLE = "César Redondo | Senior Software Engineer · RedondoLab"

# (inglés, español) en todos los pares.
T = {
    "description": ("Senior Software Engineer in Costa Rica focused on Go backend engineering, software architecture, observability, and reliable systems.",
                    "Ingeniero de software en Costa Rica especializado en backend con Go, arquitectura de software, observabilidad y sistemas confiables."),
    "skip": ("Skip to content", "Saltar al contenido"),
    "tagline": ("Engineering beyond code.", "Engineering beyond code."),
    "focus": ("Backend Engineering · Software Architecture · Observability", "Ingeniería Backend · Arquitectura de Software · Observabilidad"),
    "intro": ("I'm a software engineer with over 15 years of experience building and evolving software systems. My current focus is Go backend development, scalable software design, observability, and improving the reliability and maintainability of production applications.",
              "Soy ingeniero de software con más de 15 años de experiencia construyendo y evolucionando sistemas. Actualmente me especializo en desarrollo backend con Go, diseño de software escalable, observabilidad y mejora de la confiabilidad y mantenibilidad de aplicaciones en producción."),
    "cta_experience": ("View Experience", "Ver experiencia"),
    "cta_projects": ("Explore Projects", "Explorar proyectos"),
    "about": ("About", "Sobre mí"),
    "about_text": ("My professional journey spans backend engineering, web applications, system integrations, and software design. I care about understanding complex problems, making pragmatic technical decisions, and building maintainable systems. My recent work focuses on Go, observability with OpenTelemetry, distributed tracing, and engineering practices that improve software reliability. I'm particularly interested in software architecture, event-driven systems, and the practical application of AI in engineering.",
                   "Mi trayectoria abarca ingeniería backend, aplicaciones web, integración de sistemas y diseño de software. Me interesa comprender problemas complejos, tomar decisiones técnicas pragmáticas y construir sistemas mantenibles. Mi experiencia reciente se centra en Go, observabilidad con OpenTelemetry, trazabilidad distribuida y prácticas de ingeniería que mejoran la confiabilidad del software. Me interesan especialmente la arquitectura de software, los sistemas orientados a eventos y la aplicación práctica de inteligencia artificial en ingeniería."),
    "education": ("Education", "Educación"),
    "expertise": ("Expertise", "Especialidades"),
    "experience": ("Experience", "Experiencia"),
    "current": ("Current", "Actual"),
    "projects": ("Projects", "Proyectos"),
    "visit": ("Visit", "Visitar"),
    "ecosystem": ("motorsport ecosystem", "ecosistema para deportes de motor"),
    "projects_title": ("Selected Projects", "Proyectos destacados"),
    "services": ("RedondoLab services", "Servicios de RedondoLab"),
    "services_note": ("Independent work, separate from my employment.", "Trabajo independiente, aparte de mi empleo."),
    "contact": ("Contact", "Contacto"),
    "contact_text": ("Happy to talk about software, architecture, or your project.", "Con gusto conversamos sobre software, arquitectura o tu proyecto."),
    "privacy": ("Privacy (in Spanish)", "Privacidad"),
    "photo": (f"Photo of {NAME}", f"Foto de {NAME}"),
}

FACTS = [
    (("Now", "Hoy"), ("The Lifetime Value Co.", "The Lifetime Value Co.")),
    (("Focus", "Enfoque"), ("Go · Observability", "Go · Observabilidad")),
    (("Experience", "Experiencia"), ("15+ years", "15+ años")),
    (("Based in", "Ubicación"), ("Costa Rica", "Costa Rica")),
]

EDUCATION = [
    ("Universidad Latina de Costa Rica", ("Bachelor's degree (Bachillerato)", "Bachillerato")),
    ("Colegio Universitario de Cartago (CUC)", ("Diploma (Diplomado)", "Diplomado")),
]

EXPERTISE = [
    (("Backend Engineering", "Ingeniería Backend"), "Go (primary), Node.js, Java, REST APIs"),
    (("Software Architecture", "Arquitectura de Software"), "System Design, Microservices, Modular Monoliths, Event-driven Architecture"),
    (("Observability", "Observabilidad"), "OpenTelemetry, Grafana, Mimir, Tempo, Metrics, Distributed Tracing"),
    (("Engineering Practices", "Prácticas de ingeniería"), "Docker, GitHub Actions, CI/CD, Git, Automated Testing, TDD"),
    (("Data & Integration", "Datos e integración"), "SQL, PostgreSQL, RabbitMQ, NoSQL"),
    (("Frontend", "Frontend"), "React, Next.js, TypeScript, JavaScript, HTML, CSS"),
    (("AI & Automation (experimentation)", "IA y automatización (experimentación)"), "LLM integrations, AI-assisted development, local AI models, voice AI"),
]

# (fechas, empresa, puestos, viñetas)
EXPERIENCE = [
    (("Aug 2021 – Present", "Ago 2021 – Actualidad"), "The Lifetime Value Co. (LTV)", "Senior Software Engineer · Software Engineer", [
        ("Develop and maintain backend services and applications using Go.", "Desarrollo y mantenimiento de servicios y aplicaciones backend con Go."),
        ("Contribute to software design and the evolution of modular and distributed systems.", "Participación en el diseño de software y evolución de sistemas modulares y distribuidos."),
        ("Serve as a subject matter expert (SME) in OpenTelemetry and support observability initiatives.", "Especialista (SME) en OpenTelemetry y apoyo a iniciativas de observabilidad."),
        ("Work with metrics, distributed tracing, and dashboards using Grafana, Mimir, and Tempo.", "Trabajo con métricas, trazabilidad distribuida y dashboards con Grafana, Mimir y Tempo."),
        ("Contribute to performance analysis, operational visibility, and software reliability improvements.", "Análisis de rendimiento y mejoras en visibilidad operativa y confiabilidad."),
        ("Improve automated testing and CI/CD workflows with GitHub Actions.", "Mejora de pruebas automatizadas y flujos de CI/CD con GitHub Actions."),
        ("Collaborate on technical decisions and engineering best practices.", "Colaboración en decisiones técnicas y buenas prácticas de ingeniería."),
    ]),
    (("Oct 2015 – Jul 2021", "Oct 2015 – Jul 2021"), "Edify Software Consulting", "Senior Software Engineer · Intermediate Backend Software Engineer", [
        ("Developed microservices and integrations for digital education platforms.", "Desarrollo de microservicios e integraciones para plataformas de educación digital."),
        ("Worked on the Great Minds project, integrating digital assessment and reporting functionality with Learnosity.", "Participación en Great Minds, integrando funcionalidades de evaluación digital y reportes mediante Learnosity."),
        ("Contributed to Lumerit Education integrations using Node.js, React, RabbitMQ, Salesforce, Chargify, Shopify, and Invoice Ninja.", "Integraciones para Lumerit Education utilizando Node.js, React, RabbitMQ, Salesforce, Chargify, Shopify e Invoice Ninja."),
    ]),
    (("Jul 2014 – Sep 2015", "Jul 2014 – Sep 2015"), "Snap Finance / Snap Technology", "Software Engineer", [
        ("Contributed to software solutions for digital financing across physical and online merchants.", "Participación en soluciones tecnológicas de financiamiento digital para comercios físicos y en línea.")]),
    (("Mar 2011 – Jul 2014", "Mar 2011 – Jul 2014"), "WagerWeb", "Junior Software Engineer", [
        ("Worked on mobile web applications using GWT Mobile and HTML5.", "Desarrollo de aplicaciones web móviles con GWT Mobile y HTML5.")]),
    (("Dec 2010 – Mar 2011", "Dic 2010 – Mar 2011"), "On Code Solutions", "Front-end & .NET Developer", [
        ("Computer-based system for tracking inventory levels, orders, sales, and deliveries.", "Sistema de inventario, pedidos, ventas y entregas.")]),
    (("Jan 2009 – Feb 2010", "Ene 2009 – Feb 2010"), "INFOCOOP", "Junior Java Developer", [
        ("Internship: maintenance and new features using Oracle Forms.", "Pasantía: mantenimiento y nuevas funciones con Oracle Forms.")]),
]

ECOSYSTEM_URL = "https://overlapstream.com/es"
ECOSYSTEM_TEXT = ("A family of projects for motorsport that cover the race broadcast, the pit wall, and each driver's setup log.",
                  "Una familia de proyectos para los deportes de motor: la transmisión de la carrera, el muro de boxes y la bitácora de puesta a punto de cada piloto.")
ECOSYSTEM = [
    ("Overlap", ("Live", "En línea"),
     ("Broadcast graphics for OBS: live timing tower, results board, and social media posts.",
      "Gráficos de transmisión para OBS: torre de tiempos en vivo, tablero de resultados y publicaciones para redes."),
     ["Next.js", "React", "PostgreSQL"]),
    ("Pitwall", ("In development", "En desarrollo"),
     ("Live trackside timing from MyLaps Orbits (RMonitor), shown in the browser, with track weather from our own hardware (to be developed).",
      "Cronometraje en vivo en pista desde MyLaps Orbits (RMonitor), visible en el navegador, con clima desde hardware propio (por desarrollar)."),
     ["Go", "React", "RMonitor"]),
    ("Bitácora", ("Coming soon", "Próximamente"),
     ("A setup logbook for drivers and teams.",
      "Bitácora de puesta a punto para pilotos y equipos."),
     []),
]

# El último campo es la URL real, o None.
PROJECTS = [
    ("ACEK · Resultados de karting", ("Live", "En línea"),
     ("National karting championship site with results by round, standings, driver and team profiles, news, and event pre-registration.",
      "Sitio del campeonato nacional de kartismo: resultados por fecha, posiciones, fichas de pilotos y equipos, noticias y preinscripción a eventos."),
     ["Next.js", "TypeScript"], "https://resultados.acekcr.com/"),
    ("Reservas FIK Lindora", ("Live", "En línea"),
     ("Online booking for an indoor karting track: find the driver, choose karts, and pick heat times.",
      "Sistema de reservaciones para una pista de karting: identificar al piloto, elegir karts y escoger horarios."),
     ["Next.js", "NestJS", "PostgreSQL"], "https://reserva.fik.cr/"),
    ("AI Race Engineer", ("Experimental", "Experimental"),
     ("An exploratory voice-assistant project for sim racing, focused on telemetry, driver communication, and AI-powered interactions.",
      "Proyecto experimental de asistencia por voz para sim racing, enfocado en telemetría, comunicación con el piloto e interacciones mediante inteligencia artificial."),
     ["Go", "OpenAI", "Voice AI"], None),
]

SERVICES = [
    (("Web applications & APIs", "Aplicaciones web y APIs"), ("Custom web applications and backend services.", "Aplicaciones web y servicios backend a la medida.")),
    (("Systems integration", "Integraciones de sistemas"), ("Connecting the systems you already use.", "Conexión entre los sistemas que ya usas.")),
    (("WhatsApp automation", "Automatización de WhatsApp"), ("Chatbots for customer questions, schedules, and bookings.", "Chatbots para consultas de clientes, horarios y reservaciones.")),
]

PRIVACY = f"""<div class="doc">
<h1>Política de privacidad</h1>
<p>Aplica a los chatbots de prueba de RedondoLab en WhatsApp.</p>
<h2>Qué datos se usan</h2>
<p>Tu número de teléfono, los mensajes que envías y, si reservas, los datos de la reservación.</p>
<h2>Para qué</h2>
<p>Solo para responder tus consultas y gestionar tu reservación. No se venden ni se usan para publicidad.</p>
<h2>Quién los procesa</h2>
<p>Meta (WhatsApp) entrega los mensajes y OpenAI genera las respuestas. El historial de la conversación se guarda en memoria y se pierde al reiniciar el servicio. Las reservaciones quedan registradas en el sistema del negocio.</p>
<h2>Tus derechos</h2>
<p>Pide consultar o borrar tus datos escribiendo a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>"""


def tags(items):
    return '<ul class="tags">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def page(lang, title, description, path, main, extra_head=""):
    i = 0 if lang == "en" else 1
    home = "/" if lang == "en" else "/es/"
    nav = "".join(f'<a href="{home}#{a}">{T[k][i]}</a>' for a, k in
                  [("about", "about"), ("experience", "experience"), ("expertise", "expertise"), ("projects", "projects"), ("contact", "contact")])
    switch = '<a href="/es/" hreflang="es" lang="es">ES</a>' if lang == "en" else '<a href="/" hreflang="en" lang="en">EN</a>'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/me.jpg">
<meta property="og:locale" content="{'en_US' if lang == 'en' else 'es_CR'}">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="/style.css">{extra_head}
</head>
<body>
<a class="skip" href="#main">{T['skip'][i]}</a>
<div class="topbar"><nav class="wrap" aria-label="Main"><a class="brand" href="{home}">RedondoLab</a><span>{nav}{switch}</span></nav></div>
<div class="wrap">
<main id="main">
{main}
</main>
<footer>© 2026 RedondoLab · Costa Rica · <a href="/privacidad.html">{T['privacy'][i]}</a></footer>
</div>
</body>
</html>
"""


def home(lang):
    i = 0 if lang == "en" else 1
    t = {k: v[i] for k, v in T.items()}
    education = "".join(f"<li><strong>{school}</strong><span>{degree[i]}</span></li>" for school, degree in EDUCATION)
    expertise = "".join(f'<article class="card"><h3>{area[i]}</h3>{tags(skills.split(", "))}</article>' for area, skills in EXPERTISE)
    jobs = ""
    for n, (dates, company, roles, bullets) in enumerate(EXPERIENCE):
        badge = f' <span class="badge">{t["current"]}</span>' if n == 0 else ""
        jobs += (f'<li><p class="date">{dates[i]}</p><div><h3>{company}{badge}</h3><p class="roles">{roles}</p><ul>'
                 + "".join(f"<li>{b[i]}</li>" for b in bullets) + "</ul></div></li>")
    projects = ""
    for name, status, text, stack, url in PROJECTS:
        link = f'<p><a href="{url}">{t["visit"]} {name} →</a></p>' if url else ""
        projects += f'<article class="card"><p class="status">{status[i]}</p><h3>{name}</h3><p>{text[i]}</p>{tags(stack)}{link}</article>'
    modules = "".join(f'<article class="module"><p class="status">{status[i]}</p><h4>{name}</h4><p>{text[i]}</p>{tags(stack) if stack else ""}</article>'
                      for name, status, text, stack in ECOSYSTEM)
    ecosystem = (f'<div class="ecosystem"><h3>Overlap · {t["ecosystem"]}</h3><p>{ECOSYSTEM_TEXT[i]}</p>'
                 f'<div class="modules">{modules}</div><a class="button" href="{ECOSYSTEM_URL}">{t["visit"]} overlapstream.com →</a></div>')
    services = "".join(f'<article class="card"><h3>{name[i]}</h3><p>{text[i]}</p></article>' for name, text in SERVICES)
    facts = "".join(f"<div><dt>{FACT[i]}</dt><dd>{value[i]}</dd></div>" for FACT, value in FACTS)
    main = f"""<header class="hero">
<div>
<p class="tagline">{t['tagline']}</p>
<h1>{NAME}</h1>
<p class="role">Senior Software Engineer</p>
<p class="focus">{t['focus']}</p>
<p class="intro">{t['intro']}</p>
<a class="button solid" href="#experience">{t['cta_experience']}</a><a class="button" href="#projects">{t['cta_projects']}</a>
<p class="links"><a href="{LINKEDIN}">LinkedIn</a> <a href="{GITHUB}">GitHub</a></p>
</div>
<aside class="profile">
<img src="/me.jpg" alt="{t['photo']}" width="720" height="720">
<dl>{facts}</dl>
</aside>
</header>
<section id="about"><h2>{t['about']}</h2><div class="about"><p class="prose">{t['about_text']}</p><div><h3>{t['education']}</h3><ul class="education">{education}</ul></div></div></section>
<section id="expertise"><h2>{t['expertise']}</h2><div class="cards">{expertise}</div></section>
<section id="experience"><h2>{t['experience']}</h2><ol class="timeline">{jobs}</ol></section>
<section id="projects"><h2>{t['projects_title']}</h2>{ecosystem}<div class="cards">{projects}</div></section>
<section id="services" class="secondary"><h2>{t['services']}</h2><p>{t['services_note']}</p><div class="cards">{services}</div></section>
<section id="contact"><h2>{t['contact']}</h2><p>{t['contact_text']}</p>
<a class="button solid" href="mailto:{EMAIL}">{EMAIL}</a><a class="button" href="{LINKEDIN}">LinkedIn</a><a class="button" href="{GITHUB}">GitHub</a></section>"""
    path = "/" if lang == "en" else "/es/"
    person = {"@context": "https://schema.org", "@type": "Person", "name": NAME, "jobTitle": "Senior Software Engineer",
              "url": SITE + "/", "worksFor": {"@type": "Organization", "name": "The Lifetime Value Co."}, "sameAs": [LINKEDIN, GITHUB]}
    head = f"""
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="es" href="{SITE}/es/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>"""
    return page(lang, TITLE, t["description"], path, main, head)


class Check(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1, self.ids, self.links = 0, set(), []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.h1 += tag == "h1"
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "a":
            self.links.append(a.get("href"))


def build():
    (ROOT / "es").mkdir(exist_ok=True)
    pages = {
        "index.html": home("en"),
        "es/index.html": home("es"),
        "privacidad.html": page("es", "Privacidad · RedondoLab", "Política de privacidad de RedondoLab.", "/privacidad.html", PRIVACY),
    }
    checks = {}
    for name, text in pages.items():
        (ROOT / name).write_text(text, encoding="utf-8")
        checks[name] = Check()
        checks[name].feed(text)
    for name, check in checks.items():
        assert check.h1 == 1, f"{name}: {check.h1} h1"
        for link in check.links:
            assert link and link != "#", f"{name}: enlace vacío"
            if link.startswith(("http", "mailto:")):
                continue
            path, _, anchor = link.partition("#")
            target = name if not path else (path.lstrip("/") + "index.html" if path.endswith("/") else path.lstrip("/"))
            assert target in checks, f"{name}: {link} no existe"
            assert not anchor or anchor in checks[target].ids, f"{name}: falta #{anchor}"
    print("ok:", ", ".join(pages))


if __name__ == "__main__":
    build()
