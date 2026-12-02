"""Fuente única de N4: planes, calendario anual de entregables y chequeo de 10 preguntas (con su puntuación).
La página incrusta PLANES y PREGUNTAS como JSON; web/chequeo.js aplica la misma puntuación (tests/test_socio.py compara
Python y JS). Precios [inferencia] del prompt N4: US$500 / 900 / 1.500 al mes; diagnóstico de entrada US$400."""
from __future__ import annotations

DIAGNOSTICO = 400

PLANES = [
    {"id": "esencial", "max_usuarios": 10, "precio": 500,
     "nombre": {"en": "Essential", "es": "Esencial"},
     "incluye": {"en": ["Up to 10 users", "Quarterly passive external scan", "Managed DMARC", "Quarterly Microsoft 365 / Google review", "Quarterly restore test", "Monthly report", "Questions answered within 1 business day"],
                 "es": ["Hasta 10 usuarios", "Escaneo externo pasivo trimestral", "DMARC gestionado", "Revisión trimestral de Microsoft 365 / Google", "Prueba de restauración trimestral", "Informe mensual", "Consultas respondidas en 1 día hábil"]}},
    {"id": "estandar", "max_usuarios": 25, "precio": 900,
     "nombre": {"en": "Standard", "es": "Estándar"},
     "incluye": {"en": ["Up to 25 users", "Everything in Essential", "Policies in English and Spanish", "Help with the cyber-insurance questionnaire", "Annual tabletop exercise by video", "Payment-verification guide (anti-BEC) for your team"],
                 "es": ["Hasta 25 usuarios", "Todo lo del plan Esencial", "Políticas en español e inglés", "Ayuda con el cuestionario del seguro cibernético", "Simulacro de mesa anual por video", "Guía de verificación de pagos (anti-BEC) para su equipo"]}},
    {"id": "completo", "max_usuarios": 50, "precio": 1500,
     "nombre": {"en": "Complete", "es": "Completo"},
     "incluye": {"en": ["Up to 50 users", "Everything in Standard", "Monthly external scan instead of quarterly", "Monthly Microsoft 365 / Google review", "Two short phishing-awareness sessions a year (EN/ES)"],
                 "es": ["Hasta 50 usuarios", "Todo lo del plan Estándar", "Escaneo externo mensual en vez de trimestral", "Revisión mensual de Microsoft 365 / Google", "Dos charlas cortas al año sobre phishing (ES/EN)"]}},
]

CALENDARIO = [  # mes → entregables (además del informe mensual, que va todos los meses)
    {"en": "Entry diagnostic results, MFA for everyone, DMARC at p=none", "es": "Resultado del diagnóstico, MFA para todos, DMARC en p=none"},
    {"en": "Policies (EN/ES) and payment-verification guide", "es": "Políticas (ES/EN) y guía de verificación de pagos"},
    {"en": "Restore test #1 and external scan #1", "es": "Prueba de restauración 1 y escaneo externo 1"},
    {"en": "Microsoft 365 / Google review", "es": "Revisión de Microsoft 365 / Google"},
    {"en": "DMARC moves to p=reject", "es": "DMARC pasa a p=reject"},
    {"en": "Restore test #2, external scan #2, insurance questionnaire ready", "es": "Restauración 2, escaneo 2, cuestionario del seguro listo"},
    {"en": "Incident plan written and shared", "es": "Plan de incidentes escrito y compartido"},
    {"en": "Access review: who still has what", "es": "Revisión de accesos: quién tiene qué"},
    {"en": "Restore test #3 and external scan #3", "es": "Restauración 3 y escaneo externo 3"},
    {"en": "Phishing awareness for the team", "es": "Charla de phishing para el equipo"},
    {"en": "Annual tabletop exercise (video call)", "es": "Simulacro de mesa anual (videollamada)"},
    {"en": "Restore test #4, external scan #4, year-end report", "es": "Restauración 4, escaneo 4, informe del año"},
]

PREGUNTAS = [
    {"id": "mfa", "peso": 3, "en": "Does every email account use multi-factor authentication (MFA)?", "es": "¿Todas las cuentas de correo usan verificación en dos pasos (MFA)?",
     "riesgo": {"en": "Without MFA on every account, one stolen password is enough. In 2024 the City of Hamilton's insurer denied about CA$5 million in claims because incomplete MFA was the root cause of its ransomware attack.",
                "es": "Sin MFA en todas las cuentas, basta una contraseña robada. En 2024 la aseguradora de la ciudad de Hamilton (Canadá) negó unos 5 millones de dólares canadienses porque la falta de MFA completo fue la causa raíz de su ransomware."}},
    {"id": "copias", "peso": 3, "en": "Do you have backups that ransomware can't reach, and did you restore one in the last 6 months?", "es": "¿Tiene copias de seguridad que un ransomware no pueda alcanzar, y restauró alguna en los últimos 6 meses?",
     "riesgo": {"en": "A backup that has never been restored is a hope, not a plan. Ransomware appeared in 88% of small-business breaches in the 2025 Verizon DBIR.",
                "es": "Una copia que nunca se ha restaurado es una esperanza, no un plan. El ransomware apareció en el 88 % de las brechas de pymes del DBIR 2025 de Verizon."}},
    {"id": "pagos", "peso": 3, "en": "Before changing a supplier's bank account, does someone confirm it by phone at a number you already had?", "es": "Antes de cambiar la cuenta bancaria de un proveedor, ¿alguien lo confirma por teléfono a un número que ya tenían?",
     "riesgo": {"en": "Fake “new bank details” emails (BEC) are the most common fraud: Coalition counts BEC and funds-transfer fraud as 58% of incidents.",
                "es": "El correo falso de «nuevos datos bancarios» (BEC) es el fraude más común: Coalition cuenta el BEC y el fraude de transferencias como el 58 % de los incidentes."}},
    {"id": "dmarc", "peso": 2, "en": "Is your domain's DMARC at p=quarantine or p=reject?", "es": "¿El DMARC de su dominio está en p=quarantine o p=reject?",
     "riesgo": {"en": "Without an enforcing DMARC policy, anyone can send email that looks like it comes from your domain, to your clients and suppliers.",
                "es": "Sin una política DMARC que bloquee, cualquiera puede mandar correos que parecen de su dominio a sus clientes y proveedores."}},
    {"id": "equipos", "peso": 2, "en": "Do all computers update automatically and have antivirus or EDR turned on?", "es": "¿Todos los equipos se actualizan solos y tienen antivirus o EDR activo?",
     "riesgo": {"en": "Unpatched computers are how many attacks get in; it is also one of the first questions on insurance forms.",
                "es": "Por los equipos sin actualizar entran muchos ataques; además es de las primeras preguntas del formulario del seguro."}},
    {"id": "admins", "peso": 2, "en": "Do admins use a separate admin account, and are there only one or two of them?", "es": "¿Los administradores usan una cuenta de administrador aparte, y son solo uno o dos?",
     "riesgo": {"en": "When the everyday account is also the admin account, a single phishing email can hand over the whole company.",
                "es": "Si la cuenta del día a día es también la de administrador, un solo correo de phishing puede entregar toda la empresa."}},
    {"id": "bajas", "peso": 1, "en": "When someone leaves, are their accesses removed the same day?", "es": "Cuando alguien se va, ¿se le quitan los accesos el mismo día?",
     "riesgo": {"en": "Former employees' accounts that stay active are an open door nobody watches.",
                "es": "Las cuentas de exempleados que siguen activas son una puerta abierta que nadie vigila."}},
    {"id": "plan", "peso": 2, "en": "Is there a written plan saying who to call and what to do in an incident?", "es": "¿Hay un plan escrito que diga a quién llamar y qué hacer ante un incidente?",
     "riesgo": {"en": "In the first hours of an incident, decisions made without a plan (paying, wiping, calling no one) are the expensive ones.",
                "es": "En las primeras horas de un incidente, las decisiones sin plan (pagar, borrar todo, no avisar a nadie) son las que salen caras."}},
    {"id": "seguro", "peso": 1, "en": "Do you know which security controls your cyber insurance requires?", "es": "¿Sabe qué controles de seguridad le exige su seguro cibernético?",
     "riesgo": {"en": "If the insurance form says you have a control you don't, a claim can be denied.",
                "es": "Si el formulario del seguro dice que tiene un control que no tiene, le pueden negar la reclamación."}},
    {"id": "formacion", "peso": 1, "en": "Has the team had phishing awareness training in the last year?", "es": "¿El equipo recibió alguna charla sobre phishing en el último año?",
     "riesgo": {"en": "Most incidents start with one click. A short, practical session in the team's own language helps more than a long course.",
                "es": "La mayoría de los incidentes empiezan con un clic. Una charla corta y práctica en el idioma del equipo sirve más que un curso largo."}},
]


def evaluar(respuestas: dict[str, str], usuarios: int) -> dict:
    """respuestas: id → "si" | "no" | "nose". «No sé» cuenta como «no» (y se señala). Misma lógica que web/chequeo.js."""
    total = sum(q["peso"] for q in PREGUNTAS)
    bien = sum(q["peso"] for q in PREGUNTAS if respuestas.get(q["id"]) == "si")
    fallos = sorted((q for q in PREGUNTAS if respuestas.get(q["id"]) != "si"), key=lambda q: (-q["peso"], PREGUNTAS.index(q)))
    u = max(1, int(usuarios or 1))
    plan = next((p["id"] for p in PLANES if u <= p["max_usuarios"]), "hablar")
    return {"puntos": round(100 * bien / total), "riesgos": [q["id"] for q in fallos[:3]], "no_se": [q["id"] for q in PREGUNTAS if respuestas.get(q["id"]) == "nose"], "plan": plan}
