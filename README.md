# Movida SST+ Empresas

Producción: https://empresas.movidasst.com/

Portal comercial corporativo de La Movida de SST+. Catálogo Moodle (categoría 27), planes, cotizador progresivo, formulario de propuesta y acceso al tablero empresarial existente.

## Condiciones comerciales
- Esencial: 3–11 participantes, USD 10 por plaza del tramo y curso.
- Profesional: 12–49, USD 8 por plaza adicional.
- Corporativo: 50–99, USD 6 por plaza adicional.
- Enterprise: 100+, USD 5 por plaza adicional.
- Acceso: 60 días; duración referencial: 4 h; aprobación: 80%; sustituciones: 7 días.
- Tarifas acumulativas, no planas. Ejemplo: 100 participantes = USD 719 por curso.
- No se ofrecen demostraciones gratuitas. Los módulos históricos se conservan para mantener registros existentes.

## Arquitectura
- GitHub Pages: interfaz pública y panel administrativo protegido.
- Supabase: configuración vigente, historial, catálogo y recálculo de importes en servidor.
- Moodle: formación y evaluación.
- Google Apps Script: PDF, CRM y correo de propuesta.
- Tablero: https://tablero.movidasst.com/ (portal privado del cliente).

El formulario no formaliza automáticamente una orden de compra o matrícula; la contratación se coordina tras validar el pago.

La configuración se administra desde admin.html. La web permite consultar una estimación local si no se puede leer la configuración remota, pero deshabilita el envío automático hasta verificar configuración y servicio de propuestas. Los endpoints históricos mantienen registros de demos existentes y no aceptan nuevas solicitudes gratuitas.

## Pruebas
Ejecutar tests/validate_project.py y la validación de GitHub Actions.

Licencia: GNU Affero General Public License v3.0.

## Regla de diseño permanente de esta aplicación
Navegación por pestañas/vistas independientes en escritorio y móvil: solo se muestra la vista seleccionada. No usar una página continua con enlaces que desplacen verticalmente entre módulos. Mantener navegación inferior blanca en móvil, enlaces profundos por hash, historial del navegador y estado del cotizador al cambiar de vista.

## Modalidades de formación
Los planes y precios publicados corresponden a cursos online asincrónicos. Los cursos online sincrónicos (clases en vivo) se realizan previa coordinación con la empresa y requieren una cotización específica.

## Disponibilidad y adecuación
Toda nuestra formación se imparte exclusivamente online, en modalidad asincrónica o sincrónica previa coordinación. La disponibilidad de los cursos depende de la detección de necesidades de formación (DNF) y de la adecuación de contenidos a los riesgos y necesidades de la empresa. Plazo máximo de preparación: 15 días desde la confirmación del alcance y la recepción de la información necesaria. Los 60 días de acceso se cuentan desde la activación de matrícula. La formación online no sustituye las prácticas y verificaciones de competencia que correspondan a la empresa conforme al riesgo, tarea o normativa aplicable. La Academia no ofrece formación presencial.

## Catálogo maestro
76 temáticas en siete familias, fundamentación orientativa LOPCYMAT/NT-04-2023 y selección según IPERC/DNF. El catálogo local permanece disponible aunque Moodle no responda. Solo se asocia un ID Moodle cuando existe coincidencia exacta normalizada de título; otros cursos de Moodle se muestran aparte. Toda temática queda sujeta a adecuación en máximo 15 días. No representa disponibilidad inmediata ni acreditación de competencias prácticas.

## Evolución comercial 2027
Vistas independientes con URLs rastreables y compatibilidad con enlaces hash anteriores. Catálogo de 76 fichas orientativas, rutas trimestrales, asistente DNF por peligros, comparación de precios, estimador mixto con coordinación manual, consentimiento estadístico del ecosistema y aviso de privacidad. El precio mixto se estima por curso y no se envía al generador de PDF uniforme.
