# Guion de entrevistas de validación (10 negocios latinos en FL, TX y NY)

**Objetivo:** medir si pagarían y cuánto, antes de invertir en vender. No hay datos públicos del gasto en seguridad de las 465.202 empresas latinas con empleados en EE. UU. (Stanford GSB), así que hay que preguntarlo.

**Reglas:** solo con personas que aceptan la entrevista (contactos, clientes, referidos, cámaras de comercio con su permiso). 20 minutos, por video o teléfono, en el idioma que prefieran. No se vende nada en la entrevista. Se pide permiso para tomar notas; no se graba sin permiso.

## Preguntas (en este orden)
1. ¿A qué se dedica el negocio y cuántas personas usan correo? *(tamaño, sector)*
2. ¿Quién se ocupa hoy de la informática? ¿Es alguien de dentro, un familiar, un proveedor, un MSP? *(alternativa actual)*
3. En el último año, ¿les pasó algo? Un correo falso, una cuenta hackeada, un pago desviado, un equipo con virus. Cuénteme qué pasó y cuánto les costó. *(dolor real, no hipotético)*
4. ¿Tienen seguro cibernético? ¿Les pidieron algo para contratarlo o renovarlo? *(gatillo de compra)*
5. Si mañana le roban la contraseña del correo a alguien, ¿qué harían? *(madurez)*
6. ¿Cuánto gastan hoy en informática al mes, sumando todo? *(presupuesto de referencia)*
7. Le describo el servicio en una frase: *«cada mes me ocupo de MFA, copias que se restauran, correo que no se puede suplantar y un plan para el día malo, en español, por una cuota fija»*. ¿Qué le parece? ¿Qué le falta?
8. ¿Con qué precio diría «es caro pero lo pagaría»? ¿Y «es tan barato que desconfío»? *(Van Westendorp simplificado)*
9. ¿Quién decide una compra así y qué necesitaría ver para decir que sí? *(proceso)*
10. ¿Conoce a otro negocio que debería hacer esta entrevista? *(referido)*

## Registro (una fila por entrevista en `CRM.csv`, tipo = entrevista)
fecha · negocio (o «anónimo») · estado · usuarios · sector · incidente en 12 meses (sí/no) · seguro (sí/no) · gasto TI/mes · precio «caro pero pagaría» · precio «desconfío» · interés 1–5 · siguiente paso

## Lectura de resultados
- Si ≥ 4 de 10 dicen que pagarían ≥ US$500/mes por el plan Esencial y ≥ 3 aceptan un diagnóstico de US$400: seguir con este precio.
- Si la mayoría pone el techo en US$150–300: ofrecer el diagnóstico como producto principal y un plan «ligero» trimestral, o vender vía MSPs.
