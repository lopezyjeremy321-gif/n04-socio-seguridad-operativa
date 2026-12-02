# DECISIONES · N4

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | La herramienta de N4 es un **chequeo de 10 preguntas** en el navegador, no un escáner. | El prompt prohíbe la prospección en frío y el acceso sin autorización; un chequeo que el propio cliente contesta no toca sus sistemas y abre la conversación hacia el diagnóstico. |
| 2026-12-02 | Pesos del chequeo: MFA, copias y verificación de pagos 3; DMARC, equipos, administradores y plan de incidentes 2; bajas, seguro y formación 1. «No sé» cuenta como «no» y se avisa. | Siguen las cifras del prompt (BEC 58 % de incidentes según Coalition, ransomware en el 88 % de brechas de pymes según el DBIR 2025, caso Hamilton por MFA incompleto). Es un orden de prioridades, no una medición de riesgo. |
| 2026-12-02 | Precios: US$500 / 900 / 1.500 al mes (10 / 25 / 50 usuarios) y diagnóstico de US$400 descontable en 30 días. **[inferencia]** | Rango del prompt ($500/$900/$1.500; diagnóstico $300–500). El descuento del diagnóstico es propuesta mía para convertir a retainer; **Jeremy debe aprobarlo.** |
| 2026-12-02 | Niveles de Upwork: US$400 / 600 / 900. **[inferencia]** | El de US$600 (diagnóstico + ayuda con el cuestionario del seguro) no está en el prompt; marcado para aprobación. |
| 2026-12-02 | Calendario de 12 meses en la cabecera como firma visual. | El prompt pide un calendario de entregables; es también lo que distingue un retainer de «horas sueltas». |
| 2026-12-02 | Respuesta a incidentes: primero la línea de la aseguradora. | Muchas pólizas lo exigen; una persona sin 24/7 no puede ser el primer respondedor. |
| 2026-12-02 | Fuentes: Young Serif 400, Hanken Grotesk 400/700, DM Mono 400 (OFL-1.1, Fontsource 5.3 vía jsDelivr). | Combinación no usada en otros proyectos; permiso de descargas abiertas (2026-12-02). |
| 2026-12-02 | Datos del chequeo incrustados como JSON (`<script type="application/json">`) y leídos por `chequeo.js`. | La CSP prohíbe scripts en línea; un bloque JSON no se ejecuta, así que no necesita excepción. |
| 2026-12-02 | Bug encontrado al revisar la captura: la etiqueta «No» mostraba la lista de exclusiones (dos claves `"no"` en el diccionario). Se renombró y el verificador comprueba ahora las etiquetas. | axe no lo detecta: el texto era «accesible», solo que absurdo. |

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| Security entry diagnostic | US$400 | https://www.creem.io/payment/prod_4p3nzgcxinS7w4X391HnE3 |
| Security retainer · Essential | US$500/mes | https://www.creem.io/payment/prod_34FpMraRw8r2vNuD35y5Rq |
| Security retainer · Standard | US$900/mes | https://www.creem.io/payment/prod_4OxEm2KZOVKHXw8cApUv7g |
| Security retainer · Complete | US$1,500/mes | https://www.creem.io/payment/prod_3E1YQQyWKyMu8hC298GLWL |

