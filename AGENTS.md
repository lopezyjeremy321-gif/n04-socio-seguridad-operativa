# AGENTS.md · N4 Socio de seguridad operativa (EE. UU., negocios de 5–50 personas)

Retainer mensual sobre las pruebas PP4 (evidencias para seguros), PP11 (monitor externo) y N1 (DMARC).

| Qué | Dónde / comando |
|---|---|
| Datos únicos (planes, calendario, chequeo y su puntuación) | `socio/datos.py` (la página los incrusta; `web/chequeo.js` repite la puntuación y los tests comparan) |
| Página /security-retainer/ y /es/socio-seguridad/ | `python scripts/build_site.py` → `site/` (Vercel `n04-socio-seguridad-operativa`, Root Directory `site`) |
| Verificación (axe, móvil, chequeo real, calendario, plantillas) | `python scripts/verify_site.py` → `verificacion/resultados.json` |
| Pruebas | `python -m unittest discover -s tests -t .` |
| Negocio y plantillas | `negocio/`, `negocio/plantillas/` |

## Reglas
- **No se vende en frío.** Solo clientes de N1/N2, MSPs socios y corredores con relación. Nada se envía sin la aprobación de Jeremy.
- No usar «vCISO» como título (sin CISSP/CISM). No ofrecer 24/7. No prometer que no habrá incidentes.
- Accesos solo con autorización escrita, de solo lectura por defecto, cuentas nominales con MFA. Escaneos solo pasivos.
- Datos de clientes en `clientes/` (fuera de git), borrados a los 30 días.
