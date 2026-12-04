"""Genera site/: /security-retainer/ (EN, también en /) y /es/socio-seguridad/ (ES, también en /es/), con el calendario del año
como firma, el chequeo de 10 preguntas, planes, diagnóstico de entrada, plantillas y resúmenes PDF. Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from socio.datos import CALENDARIO, DIAGNOSTICO, PLANES, PREGUNTAS  # noqa: E402

SITE = ROOT / "site"
URL = "https://n04-socio-seguridad-operativa.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n04-socio-seguridad-operativa"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
CASOS = {"P4": "https://pp04-evidencias-seguro-cibernetico.vercel.app", "P11": "https://pp11-vigia-externo.vercel.app", "N1": "https://n01-dmarc-llave-en-mano.vercel.app"}
E = html.escape
MESES = {"en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]}
PLANTILLAS = [("INFORME-MENSUAL.md", "Monthly report", "Informe mensual"), ("POLITICAS.md", "Security policies (EN/ES)", "Políticas de seguridad (ES/EN)"),
              ("PLAN-INCIDENTES.md", "Incident plan", "Plan de incidentes"), ("REGISTRO-RESTAURACION.csv", "Restore-test log", "Registro de pruebas de restauración"),
              ("GUIA-VERIFICACION-PAGOS.md", "Payment-verification guide (anti-BEC)", "Guía de verificación de pagos (anti-BEC)")]

T = {
    "en": {"path": "/security-retainer/", "other": "/es/socio-seguridad/", "ol": "Español", "title": "IT security retainer for 5–50 person firms",
           "desc": "A monthly IT security retainer for small firms in the US: MFA, backups that restore, DMARC, Microsoft 365 or Google reviews, insurance questionnaires and a written incident plan, in English and Spanish. No 24/7, said plainly.",
           "skip": "Skip to content", "tag": "Jeiperd Solutions", "reg": "A year of security, month by month",
           "h1": "IT security retainer for small firms of 5 to 50 people", "hero": "The security work a 15-person firm never gets to, done every month. I'm Jeremy, an IT security technician working remotely from the Dominican Republic (UTC-4). For a fixed monthly fee I take care of the controls that stop most incidents at small firms: MFA, backups tested by restoring them, email that can't be spoofed, and a plan for the bad day. In English or Spanish, for you and your team.",
           "cta": "Take the 2-minute check", "cta2": "Book 15 minutes", "cal_h": "What lands each month (plus a monthly report)",
           "para_h": "Who this is for", "para": ["Clients who already did their DMARC or accessibility project with me and want the next step.", "Firms whose MSP or insurance broker works with me.", "Latino-owned businesses in the US that want security explained in Spanish, with English documents for the insurer."],
           "no_cold": "I don't sell this to strangers: it needs access and trust. If you're new, start with the entry diagnostic.",
           "chk_h": "2-minute check", "chk_p": "Ten yes/no questions. It runs in your browser and nothing is sent. It's a conversation starter, not an audit.",
           "r_si": "Yes", "r_no": "No", "r_nose": "Not sure", "usuarios": "How many people use email at your firm?", "chk_btn": "See my result",
           "chk_txt": {"puntos": "Your score: {n} of 100", "primero": "Start here:", "nose": "(You weren't sure: that's worth checking.)", "plan": "Suggested plan: {plan}, US${precio} a month.", "hablar": "More than 50 users: let's talk about scope first.", "diag": "The first step is the entry diagnostic (US$400), which checks all of this with your real accounts, read-only."},
           "planes_h": "Plans", "mes": "/month", "diag_h": "Entry diagnostic · US$400", "diag": "Fixed price, about two weeks: passive external scan, read-only Microsoft 365 or Google review, backup and payment-process questions, and a prioritized plan in plain language. If you start a retainer within 30 days, the US$400 is credited to the first month.",
           "no_h": "What's not included", "no": ["24/7 monitoring or on-call: one person can't honestly offer it. Questions are answered within 1 business day.", "Forensic incident response: I help you follow your plan and call the right people (your insurer's hotline, an IR firm).", "Guarantees: security work lowers risk; it can't make an incident impossible.", "Access without written authorization, or admin rights I don't need."],
           "caso_h": "Why the boring controls matter", "caso": "In 2024 the City of Hamilton (Canada) was hit by ransomware. Its insurer denied about CA$5 million in claims because incomplete MFA was the root cause, and the city carried recovery costs of about CA$18.3 million (CBC).",
           "prueba_h": "Proof of work", "prueba": [("Insurance evidence generator (P4)", "P4"), ("External attack-surface monitor (P11)", "P11"), ("DMARC to p=reject, done for you (N1)", "N1")],
           "tpl_h": "Templates you get", "faq_h": "Questions",
           "faq": [("Are you a vCISO?", "No. I don't hold CISSP or CISM, so I don't use that title. This is an operational security retainer: the hands-on work, done every month."),
                   ("What if we get hacked?", "Call your insurer's incident line first (it's usually a condition of the policy). I help you follow the incident plan we wrote, preserve evidence and coordinate with the responders."),
                   ("Do you need admin access?", "Read-only access for reviews, with a named account and MFA. Changes are agreed in writing and, where possible, done by you or your IT provider with my guidance."),
                   ("Can you work with our current IT person or MSP?", "Yes, that's the best setup: they keep running things day to day and I take the security calendar.")],
           "contact_h": "Contact", "foot": "Jeremy López · Jeiperd Solutions · Santo Domingo Este, Dominican Republic (UTC-4)", "resumen": "Plan summary (PDF)"},
    "es": {"path": "/es/socio-seguridad/", "other": "/security-retainer/", "ol": "English", "title": "Socio de seguridad operativa para firmas de 5 a 50 personas",
           "desc": "Seguridad informática por cuota mensual para negocios pequeños en EE. UU.: MFA, copias que se restauran, DMARC, revisión de Microsoft 365 o Google, cuestionarios del seguro y un plan de incidentes escrito, en español e inglés. Sin 24/7, dicho claramente.",
           "skip": "Saltar al contenido", "tag": "Jeiperd Solutions", "reg": "Un año de seguridad, mes a mes",
           "h1": "Seguridad informática mensual para firmas de 5 a 50 personas", "hero": "El trabajo de seguridad que una firma de 15 personas nunca tiene tiempo de hacer, hecho cada mes. Soy Jeremy, técnico de seguridad informática y trabajo en remoto desde República Dominicana (UTC-4). Por una cuota mensual fija me ocupo de los controles que frenan la mayoría de los incidentes en un negocio pequeño: MFA, copias de seguridad probadas restaurándolas, un correo que nadie puede suplantar y un plan para el día malo. En español o en inglés, para usted y su equipo.",
           "cta": "Haga el chequeo de 2 minutos", "cta2": "Agenda 15 minutos", "cal_h": "Qué llega cada mes (además del informe mensual)",
           "para_h": "Para quién es", "para": ["Clientes que ya hicieron conmigo su proyecto de DMARC o de accesibilidad y quieren el siguiente paso.", "Firmas cuyo MSP o corredor de seguros trabaja conmigo.", "Negocios latinos en EE. UU. que quieren la seguridad explicada en español y los documentos en inglés para la aseguradora."],
           "no_cold": "No lo vendo a desconocidos: requiere accesos y confianza. Si es nuevo, empiece por el diagnóstico de entrada.",
           "chk_h": "Chequeo de 2 minutos", "chk_p": "Diez preguntas de sí o no. Se calcula en su navegador y no se envía nada. Sirve para empezar la conversación; no es una auditoría.",
           "r_si": "Sí", "r_no": "No", "r_nose": "No sé", "usuarios": "¿Cuántas personas usan correo en su negocio?", "chk_btn": "Ver mi resultado",
           "chk_txt": {"puntos": "Su puntuación: {n} de 100", "primero": "Empiece por aquí:", "nose": "(No lo sabía: vale la pena comprobarlo.)", "plan": "Plan sugerido: {plan}, US${precio} al mes.", "hablar": "Más de 50 usuarios: hablemos primero del alcance.", "diag": "El primer paso es el diagnóstico de entrada (US$400), que comprueba todo esto con sus cuentas reales, en solo lectura."},
           "planes_h": "Planes", "mes": "/mes", "diag_h": "Diagnóstico de entrada · US$400", "diag": "Precio fijo, unas dos semanas: escaneo externo pasivo, revisión de Microsoft 365 o Google en solo lectura, preguntas sobre copias y pagos, y un plan priorizado en lenguaje claro. Si empieza un plan mensual en los 30 días siguientes, los US$400 se descuentan del primer mes.",
           "no_h": "Lo que no incluye", "no": ["Monitoreo o guardia 24/7: una persona no puede ofrecerlo con honestidad. Las consultas se responden en 1 día hábil.", "Respuesta forense a incidentes: le ayudo a seguir su plan y a llamar a quien corresponde (la línea de incidentes de su aseguradora, una firma especializada).", "Garantías: el trabajo de seguridad baja el riesgo, pero no hace imposible un incidente.", "Accesos sin autorización escrita, o permisos de administrador que no necesito."],
           "caso_h": "Por qué importan los controles aburridos", "caso": "En 2024 la ciudad de Hamilton (Canadá) sufrió un ransomware. Su aseguradora negó unos 5 millones de dólares canadienses porque la falta de MFA completo fue la causa raíz, y la ciudad cargó con unos 18,3 millones de recuperación (CBC).",
           "prueba_h": "Trabajo que lo respalda", "prueba": [("Generador de evidencias para el seguro (P4)", "P4"), ("Monitor de superficie de ataque externa (P11)", "P11"), ("DMARC a p=reject, llave en mano (N1)", "N1")],
           "tpl_h": "Plantillas que recibe", "faq_h": "Preguntas",
           "faq": [("¿Usted es un vCISO?", "No. No tengo CISSP ni CISM, así que no uso ese título. Esto es un servicio de seguridad operativa: el trabajo práctico, hecho cada mes."),
                   ("¿Y si nos hackean?", "Llame primero a la línea de incidentes de su aseguradora (suele ser condición de la póliza). Yo le ayudo a seguir el plan que escribimos, a conservar las evidencias y a coordinar con quien responda."),
                   ("¿Necesita acceso de administrador?", "Acceso de solo lectura para las revisiones, con una cuenta a mi nombre y MFA. Los cambios se acuerdan por escrito y, cuando se puede, los hace usted o su proveedor de TI con mi guía."),
                   ("¿Puede trabajar con nuestro informático o nuestro MSP?", "Sí, es lo ideal: ellos siguen con el día a día y yo me ocupo del calendario de seguridad.")],
           "contact_h": "Contacto", "foot": "Jeremy López · Jeiperd Solutions · Santo Domingo Este, República Dominicana (UTC-4)", "resumen": "Resumen de los planes (PDF)"},
}


# Página propia del diagnóstico de entrada (producto aparte en negocio/creem-links.json). Solo hechos de negocio/DIAGNOSTICO.md
# y negocio/CREEM-PRODUCTOS.md.
DIAG = {
    "en": {"path": "/security-diagnostic/", "other": "/es/diagnostico-seguridad/", "ol": "Español", "enlace": "See the entry diagnostic: US$400, read-only",
           "title": "Security diagnostic for small firms", "desc": "Fixed-price, read-only security diagnostic for 5–50 person firms: external passive scan, Microsoft 365 or Google review, interview and a prioritized plan.",
           "h1": "Security entry diagnostic for small firms, US$400",
           "hero": "In about two weeks you find out where your firm stands on the controls that stop most incidents at small businesses, and you get a prioritized plan in plain language that you can carry out with or without a monthly retainer. Fixed price, read-only access.",
           "cta": "Buy the diagnostic for US$400", "cta2": "Book 15 minutes",
           "inc_h": "What's included", "inc": [
               ("External, passive", "Subdomains in public Certificate Transparency logs, email (SPF, DKIM, DMARC), browser protections, dangling DNS records and visible software checked against the CISA KEV catalog."),
               ("Microsoft 365 or Google, read-only", "MFA per user, administrators, external forwarding, legacy authentication, sharing settings and the audit log."),
               ("A 45-minute interview", "The ten questions of the 2-minute check, plus backups (has one ever been restored?), how payments are verified, joiners and leavers, and your insurance questionnaire if you have one."),
               ("A plain-language report in English or Spanish", "A traffic light per control, the first 5 fixes in order, who does them and how long they take, and which monthly plan fits, if any."),
               ("A 30-minute call", "We go through the report together.")],
           "antes_h": "What I need before starting", "antes": ["Written authorization: domains, the Microsoft 365 or Google Workspace tenant, accounts and dates.", "A named read-only account with MFA (Microsoft 365: Global Reader and Security Reader; Google: a read-only role).", "One contact person and 45 minutes for the interview."],
           "no_h": "What's not included", "no": ["Fixes: they are quoted separately or go into a monthly plan.", "Active or port scanning.", "Code review.", "Response to an incident in progress."],
           "plazo_h": "Timing, payment and data", "plazo": ["Paid up front through Creem (merchant of record: it handles tax and invoices).", "The report is delivered within 10 business days from when the access arrives.", "If you start a monthly plan within 30 days of the report, the US$400 is credited to the first month.", "Screenshots and exports are stored encrypted outside public repositories and deleted 30 days after the report is delivered."],
           "pagar": "Pay for the diagnostic with Creem", "retainer": "After the diagnostic: the monthly security retainer", "check": "Not sure yet? Take the free 2-minute check",
           "foot": "Jeremy López · Jeiperd Solutions · Santo Domingo Este, Dominican Republic (UTC-4)"},
    "es": {"path": "/es/diagnostico-seguridad/", "other": "/security-diagnostic/", "ol": "English", "enlace": "Vea el diagnóstico de entrada: US$400, en solo lectura",
           "title": "Diagnóstico de seguridad para pymes", "desc": "Diagnóstico de seguridad de precio fijo y en solo lectura para firmas de 5 a 50 personas: escaneo externo pasivo, revisión de Microsoft 365 o Google, entrevista y plan.",
           "h1": "Diagnóstico de seguridad de entrada para pymes, US$400",
           "hero": "En unas dos semanas sabe dónde está su negocio en los controles que frenan la mayoría de los incidentes en una empresa pequeña, y recibe un plan priorizado en lenguaje claro que puede ejecutar con o sin el plan mensual. Precio fijo y acceso de solo lectura.",
           "cta": "Contrate el diagnóstico por US$400", "cta2": "Agenda 15 minutos",
           "inc_h": "Qué incluye", "inc": [
               ("Externo y pasivo", "Subdominios en los registros públicos de Certificate Transparency, correo (SPF, DKIM, DMARC), protecciones del navegador, registros DNS colgados y software visible cruzado con el catálogo KEV de CISA."),
               ("Microsoft 365 o Google en solo lectura", "MFA por usuario, administradores, reenvíos externos, autenticación heredada, uso compartido y registro de auditoría."),
               ("Entrevista de 45 minutos", "Las diez preguntas del chequeo de 2 minutos, más copias de seguridad (¿se restauró alguna?), cómo se verifican los pagos, altas y bajas de personal, y el cuestionario del seguro si lo tiene."),
               ("Informe en lenguaje claro, en español o inglés", "Semáforo por control, los 5 primeros arreglos en orden, quién los hace y cuánto tardan, y qué plan mensual encaja, si encaja alguno."),
               ("Llamada de 30 minutos", "Repasamos juntos el informe.")],
           "antes_h": "Qué necesito antes de empezar", "antes": ["Autorización escrita: dominios, tenant de Microsoft 365 o Google Workspace, cuentas y fechas.", "Una cuenta nominal de solo lectura con MFA (Microsoft 365: Lector global y Lector de seguridad; Google: un rol de solo lectura).", "Una persona de contacto y 45 minutos para la entrevista."],
           "no_h": "Lo que no incluye", "no": ["Arreglos: se presupuestan aparte o entran en un plan mensual.", "Escaneo activo o de puertos.", "Revisión de código.", "Respuesta a un incidente en curso."],
           "plazo_h": "Plazo, pago y datos", "plazo": ["Pago por adelantado a través de Creem (comercio registrado: se ocupa de impuestos y facturas).", "El informe se entrega en 10 días hábiles desde que llegan los accesos.", "Si empieza un plan mensual en los 30 días siguientes al informe, los US$400 se descuentan del primer mes.", "Las capturas y exportaciones se guardan cifradas fuera de repositorios públicos y se borran 30 días después de entregar el informe."],
           "pagar": "Pagar el diagnóstico con Creem", "retainer": "Después del diagnóstico: el plan mensual de seguridad", "check": "¿Aún no lo tiene claro? Haga el chequeo gratuito de 2 minutos",
           "foot": "Jeremy López · Jeiperd Solutions · Santo Domingo Este, República Dominicana (UTC-4)"},
}


def creem_url(nombre: str) -> str:
    return next(l["url"] for l in json.loads((ROOT / "negocio" / "creem-links.json").read_text(encoding="utf-8")) if l["nombre"] == nombre)


def head(lang, t, alt=("/security-retainer/", "/es/socio-seguridad/")):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}"><link rel="canonical" href="{URL}{t["path"]}">
<link rel="alternate" hreflang="en" href="{URL}{alt[0]}"><link rel="alternate" hreflang="es" href="{URL}{alt[1]}"><meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}">
<meta property="og:image" content="{URL}/og.png"><meta name="theme-color" content="#16302b"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def calendario(lang) -> str:
    return '<ol class="anio">' + "".join(f'<li><span class="m">{MESES[lang][i]}</span><span class="e">{E(c[lang])}</span></li>' for i, c in enumerate(CALENDARIO)) + "</ol>"


def page(lang: str) -> str:
    t, es = T[lang], lang == "es"
    preg = "".join(f'''<fieldset><legend>{i + 1}. {E(q[lang])}</legend><div class="opc">{"".join(f'<label><input type="radio" name="{q["id"]}" value="{v}"{" required" if v == "si" else ""}> {t["r_" + v]}</label>' for v in ("si", "no", "nose"))}</div></fieldset>''' for i, q in enumerate(PREGUNTAS))
    datos = {"preguntas": PREGUNTAS, "planes": [{k: p[k] for k in ("id", "max_usuarios", "precio", "nombre")} for p in PLANES], "textos": t["chk_txt"]}
    precio = (lambda n: f"{n:,}".replace(",", ".")) if es else (lambda n: f"{n:,}")
    planes = "".join(f'<div class="plan"><h3>{E(p["nombre"][lang])}</h3><p class="precio"><b>US${precio(p["precio"])}</b>{t["mes"]}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in p["incluye"][lang])}</ul></div>' for p in PLANES)
    prueba = "".join(f'<li><a href="{CASOS[c]}{"/es/" if es else "/"}">{E(n)}</a></li>' for n, c in t["prueba"])
    tpl = "".join(f'<li><a href="/plantillas/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in PLANTILLAS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "areaServed": "US", "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    return head(lang, t) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="#chequeo-h">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p>
<h2 class="cal-h">{t["cal_h"]}</h2>{calendario(lang)}</div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-para"><h2 id="h-para">{t["para_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["para"])}</ul><p class="aviso">{E(t["no_cold"])} <a href="{DIAG[lang]["path"]}">{E(DIAG[lang]["enlace"])}</a></p></section>
<section aria-labelledby="chequeo-h"><h2 id="chequeo-h">{t["chk_h"]}</h2><p class="lead">{E(t["chk_p"])}</p>
<form id="chequeo" class="chequeo">{preg}<label class="usuarios" for="usuarios">{t["usuarios"]}</label><input id="usuarios" name="usuarios" type="number" min="1" max="500" value="12" inputmode="numeric"><button class="cta" type="submit">{t["chk_btn"]}</button></form>
<div id="chequeo-out" class="chequeo-out" aria-live="polite" tabindex="-1"></div>
<script type="application/json" id="datos-chequeo">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="h-planes"><h2 id="h-planes">{t["planes_h"]}</h2><div class="planes">{planes}</div>
<h3>{t["diag_h"]}</h3><p class="lead">{E(t["diag"])}</p><p><a href="{DIAG[lang]["path"]}">{E(DIAG[lang]["enlace"])}</a></p><p><a class="cta sec" href="{CAL}">{t["cta2"]}</a> <a href="/resumen-{lang}.pdf">{t["resumen"]}</a></p></section>
<section aria-labelledby="h-no"><h2 id="h-no">{t["no_h"]}</h2><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in t["no"])}</ul></section>
<section aria-labelledby="h-caso"><h2 id="h-caso">{t["caso_h"]}</h2><p class="lead">{E(t["caso"])} <a href="https://www.cbc.ca/lite/story/1.7597713">CBC</a></p></section>
<section aria-labelledby="h-prueba"><h2 id="h-prueba">{t["prueba_h"]}</h2><ul>{prueba}</ul><h3>{t["tpl_h"]}</h3><ul>{tpl}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-contact"><h2 id="h-contact">{t["contact_h"]}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer><script src="/chequeo.js"></script></body></html>"""


def diagnostico(lang: str) -> str:
    t, es = DIAG[lang], lang == "es"
    pago = creem_url("Security entry diagnostic")
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["h1"], "description": t["desc"], "url": URL + t["path"], "areaServed": "US",
          "serviceType": "IT security assessment", "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL},
          "offers": {"@type": "Offer", "price": str(DIAGNOSTICO), "priceCurrency": "USD", "url": pago}}
    li = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
    inc = "".join(f"<li><b>{E(a)}.</b> {E(b)}</li>" for a, b in t["inc"])
    otro = DIAG["en" if es else "es"]
    base = T[lang]["path"]
    return head(lang, {"title": t["title"], "desc": t["desc"], "path": t["path"]}, (DIAG["en"]["path"], DIAG["es"]["path"])) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{"Saltar al contenido" if es else "Skip to content"}</a>
<header class="hallmark"><div class="bar"><a class="tag" href="{base}">Jeiperd Solutions</a><a href="{otro["path"]}" hreflang="{"en" if es else "es"}" lang="{"en" if es else "es"}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="{E(pago)}" rel="noopener">{E(t["cta"])}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-inc"><h2 id="h-inc">{t["inc_h"]}</h2><ul class="note">{inc}</ul></section>
<section aria-labelledby="h-antes"><h2 id="h-antes">{t["antes_h"]}</h2><ul class="note">{li(t["antes"])}</ul></section>
<section aria-labelledby="h-no"><h2 id="h-no">{t["no_h"]}</h2><ul class="no">{li(t["no"])}</ul></section>
<section id="comprar" aria-labelledby="h-plazo"><h2 id="h-plazo">{t["plazo_h"]}</h2><ul class="note">{li(t["plazo"])}</ul>
<p><a href="{E(pago)}" rel="noopener">{E(t["pagar"])}</a></p><p><a href="{base}">{E(t["retainer"])}</a></p><p><a href="{base}#chequeo-h">{E(t["check"])}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="mailto:{MAIL}">{MAIL}</a> · <a href="{REPO}">GitHub</a></p></footer></body></html>"""


def resumen(lang: str) -> str:
    t, es = T[lang], lang == "es"
    cal = "".join(f"<tr><td>{MESES[lang][i]}</td><td>{E(c[lang])}</td></tr>" for i, c in enumerate(CALENDARIO))
    pl = "".join(f'<tr><td><b>{E(p["nombre"][lang])}</b><br>US${p["precio"]:,}{t["mes"]}</td><td>{"; ".join(E(x) for x in p["incluye"][lang])}</td></tr>' for p in PLANES)
    if es:
        pl = pl.replace("1,500", "1.500")
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>@page{{size:A4;margin:14mm}}body{{font:10pt/1.45 Segoe UI,Arial,sans-serif;color:#1b1f1d}}
h1{{font:700 18pt Segoe UI,sans-serif;margin:0 0 6px}}h2{{font-size:12pt;margin:12px 0 4px;border-bottom:2px solid #16302b}}table{{border-collapse:collapse;width:100%}}td{{border:1px solid #cfd6d2;padding:4px 6px;vertical-align:top}}</style></head><body>
<p>{t["reg"]}</p><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p><h2>{t["planes_h"]}</h2><table>{pl}</table><p><b>{t["diag_h"]}.</b> {E(t["diag"])}</p>
<h2>{t["cal_h"]}</h2><table>{cal}</table><h2>{t["no_h"]}</h2><ul>{"".join(f"<li>{E(x)}</li>" for x in t["no"])}</ul>
<p><b>Jeremy López · Jeiperd Solutions</b> · {MAIL} · {CAL} · {URL}</p></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/socio-seguridad", "security-retainer", "plantillas", DIAG["en"]["path"].strip("/"), DIAG["es"]["path"].strip("/")):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "chequeo.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    for f, *_ in PLANTILLAS:
        shutil.copy(ROOT / "negocio" / "plantillas" / f, SITE / "plantillas" / f)
    for lang, rutas in (("en", ("", "security-retainer")), ("es", ("es", "es/socio-seguridad"))):
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    for l in ("en", "es"):
        (SITE / DIAG[l]["path"].strip("/") / "index.html").write_text(diagnostico(l), encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        for l in ("en", "es"):
            pg.set_content(resumen(l))
            pg.pdf(path=str(SITE / f"resumen-{l}.pdf"), format="A4", print_background=True)
        b.close()
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/security-retainer/", "/es/socio-seguridad/", DIAG["en"]["path"], DIAG["es"]["path"])) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
