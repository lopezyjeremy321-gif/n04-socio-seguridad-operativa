# N4 · Socio de seguridad operativa para firmas de 5 a 50 personas

Servicio mensual de seguridad informática para negocios pequeños en EE. UU. (y negocios latinos que la quieren explicada en español): MFA, copias que se restauran, DMARC, revisión de Microsoft 365 o Google, ayuda con el cuestionario del seguro, políticas ES/EN, plan de incidentes y simulacro anual. **Sin 24/7, dicho claramente.** No es un «vCISO» (Jeremy no tiene CISSP ni CISM).

Página: https://n04-socio-seguridad-operativa.vercel.app/es/socio-seguridad/ · English: https://n04-socio-seguridad-operativa.vercel.app/security-retainer/

> **No se vende en frío.** Es el segundo paso para clientes de N1/N2, o llega vía MSPs (N3) y corredores de seguros.

![Página, modo oscuro](docs/capturas/pagina-oscuro.png)
![Chequeo](docs/capturas/chequeo.png)
![Móvil](docs/capturas/movil-oscuro.png)

## Qué incluye
- **Página EN/ES** con el calendario del año como firma (qué llega cada mes), planes de US$500 / 900 / 1.500 al mes, diagnóstico de entrada de US$400, lo que no incluye y el caso Hamilton.
- **Chequeo de 10 preguntas** que se calcula en el navegador (no se envía nada): puntuación ponderada, los 3 riesgos a atacar primero explicados en lenguaje claro, aviso cuando la respuesta fue «no sé» y plan sugerido según el número de usuarios.
- **Plantillas** (`negocio/plantillas/`): informe mensual, políticas ES/EN, plan de incidentes de una página, registro de pruebas de restauración y guía de verificación de pagos (anti-BEC).
- **Negocio** (`negocio/`): contrato EN/ES (alcance cerrado, exclusiones, límite de responsabilidad, accesos de solo lectura por escrito, 30 días de aviso), SOW del diagnóstico, mensajes de upsell (N1/N2), corredores y MSPs, guion de 10 entrevistas de validación, textos de Upwork/Contra, CRM y productos de Creem.

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Chequeo usado en el navegador (MFA no, copias «no sé», pagos no, resto sí; 18 usuarios) | 55/100, 3 riesgos en orden, aviso de «no sé», plan Estándar US$900 |
| Chequeo JS = Python en 6 casos | sí |
| Calendario | 12 meses |
| Plantillas y PDF servidos | 7 de 7 |
| Accesibilidad (axe, EN y ES, claro y oscuro, con el resultado visible) | 0 violaciones |
| Móvil 390 px sin scroll horizontal | sí |
| Errores de JavaScript | 0 |
| Pruebas | 7/7 OK |

## Cómo correrlo
```
pip install -r requirements.txt
python scripts/build_site.py
python scripts/verify_site.py
python -m unittest discover -s tests -t .
```

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
