# Diagnóstico de entrada · US$400 precio fijo (SOW)

**Objetivo:** en unas dos semanas, saber dónde está el negocio en los controles que frenan la mayoría de los incidentes, y dejar un plan priorizado que se pueda ejecutar con o sin el plan mensual.

## Requisitos antes de empezar
- Autorización escrita (Anexo C del contrato o carta de autorización): dominios, tenant de Microsoft 365 o Google Workspace, cuentas y fechas.
- Cuenta nominal con MFA de **solo lectura** (Microsoft 365: Lector global + Lector de seguridad; Google: rol de solo lectura).
- Una persona de contacto y 45 minutos para la entrevista.

## Qué incluye
1. **Externo, pasivo** (con PP11 `pp11-vigia-externo`): subdominios en los registros públicos de Certificate Transparency, correo (SPF, DKIM, DMARC), protecciones del navegador, registros DNS colgados y software visible cruzado con CISA KEV.
2. **Microsoft 365 / Google en solo lectura** (con PP4 `pp04-evidencias-seguro-cibernetico`): MFA por usuario, administradores, reenvíos externos, autenticación heredada, uso compartido, registro de auditoría.
3. **Entrevista de 45 min** con las 10 preguntas del chequeo, más copias de seguridad (¿se restauró alguna?), proceso de pagos (¿se verifica por teléfono?), altas y bajas, y el cuestionario del seguro si lo hay.
4. **Informe en lenguaje claro (ES/EN)**: semáforo por control, los 5 primeros arreglos en orden, quién los hace y cuánto tardan, y qué plan mensual encaja (si encaja alguno).
5. **Llamada de 30 min** para repasar el informe.

## Qué no incluye
Arreglos (se presupuestan aparte o entran en el plan mensual), escaneo activo o de puertos, revisión de código, respuesta a incidentes en curso.

## Plazos y pago
Pago por adelantado (Creem). Entrega del informe en 10 días hábiles desde que llegan los accesos. Si el cliente empieza un plan mensual en los 30 días siguientes al informe, los US$400 se descuentan del primer mes.

## Datos
Las capturas y exportaciones se guardan cifradas fuera de git (`clientes/`) y se borran a los 30 días de entregar el informe.
