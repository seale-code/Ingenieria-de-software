# DOC-09: Evaluación de vulnerabilidades y seguridad del software

**Proyecto:** Inkafarma – Pedidos entre sucursales  
**Responsable de documentación:** Anderson Delerna  
**Versión:** 1.0  
**Fecha de documentación:** 1 de diciembre de 2026  
**Repositorio:** https://github.com/seale-code/Ingenieria-de-software  
**Issue:** [#68 – DOC-09](https://github.com/seale-code/Ingenieria-de-software/issues/68)

---

## 1. Introducción

Este documento consolida la evaluación de vulnerabilidades y seguridad del sistema Inkafarma. La revisión toma como base el código y la documentación versionados en el repositorio, así como los resultados de análisis y pruebas registrados en las evidencias del proyecto.

La aplicación implementa una tienda web con frontend HTML, CSS y JavaScript, backend Flask, API REST y persistencia SQLite. Por ello, la evaluación considera tanto los componentes de aplicación como las operaciones de negocio relacionadas con pedidos, reservas, precios, inventario, sesiones y acceso del personal.

Este informe distingue entre hallazgos detectados en la línea base, correcciones documentadas y riesgos u observaciones que todavía requieren seguimiento. No se presentan como recién ejecutadas pruebas que corresponden a registros históricos.

## 2. Objetivos

### 2.1. Objetivo general

Evaluar la seguridad del sistema Inkafarma mediante la identificación, clasificación y seguimiento de vulnerabilidades en el código fuente, las dependencias, la base de datos y la aplicación web, proponiendo medidas de mitigación y verificando las correcciones con evidencias reproducibles.

### 2.2. Objetivos específicos

- Revisar el código Python y los componentes de la aplicación web.
- Analizar el código mediante Bandit.
- Auditar las dependencias Python mediante pip-audit.
- Revisar la seguridad de las consultas y operaciones sobre SQLite.
- Evaluar controles de autenticación, autorización, sesión y CSRF.
- Considerar riesgos de inyección SQL, XSS, exposición de datos y abuso de la lógica de negocio.
- Clasificar los hallazgos por probabilidad, impacto y prioridad.
- Registrar las medidas correctivas, las pruebas de retest y los riesgos residuales.

## 3. Alcance y metodología

### 3.1. Componentes incluidos

| Componente | Elementos revisados |
|---|---|
| Backend | Aplicación Flask, rutas, servicios de pedidos, logística, inventario, seguimiento y operaciones. |
| API REST | Endpoints públicos y operativos, validación de entradas, respuestas y controles de sesión. |
| Frontend | Páginas HTML, hojas CSS y JavaScript de catálogo y operaciones. |
| Base de datos | SQLite, esquema, migraciones, transacciones, reservas e integridad de inventario. |
| Dependencias | Inventarios Python de ejecución y herramientas de prueba. |
| Seguridad operativa | Identidad del personal, roles, sucursales, sesiones, verificación telefónica y límites de intentos. |

### 3.2. Límites de la evaluación

La evaluación documentada se realizó sobre el código y entornos locales controlados del proyecto. No constituye una auditoría de infraestructura pública, dominio de producción, firewall, sistema operativo, servicios externos ni de la marca comercial fuera de este repositorio. Las pruebas de navegador y HTTPS descritas se ejecutaron en el entorno local indicado por sus evidencias; el certificado y dominio definitivos deben verificarse en el despliegue real.

La evaluación tampoco equivale a una certificación completa OWASP ASVS ni a una cobertura exhaustiva de OWASP WSTG.

### 3.3. Criterio de riesgo

Se utiliza la valoración cualitativa P × I descrita en la metodología de seguridad del proyecto; no corresponde a una puntuación CVSS.

- **Probabilidad:** 1 = requiere condiciones poco frecuentes; 2 = requiere credencial, acción o configuración adicional; 3 = accesible mediante una función pública de uso ordinario.
- **Impacto:** 1 = efecto limitado y recuperable; 2 = afectación operativa acotada; 3 = exposición de información o alteración relevante.
- **Nivel:** 1–3 bajo, 4–6 medio y 7–9 alto.

La prioridad P1 corresponde a controles necesarios antes del uso operativo indicado; P2, antes de ampliar el entorno afectado.

## 4. Herramientas y resultados registrados

Los resultados de esta sección se toman de los informes y archivos de evidencia ya versionados en el repositorio. No representan una nueva ejecución realizada al crear este documento.

### 4.1. Bandit

Bandit 1.9.4 se ejecutó sobre `src` y `scripts`. El informe histórico registra 37 alertas: 6 de severidad media y 31 de severidad baja, sin errores del analizador.

Las alertas fueron sometidas a triaje. Se identificaron seis alertas B608 relacionadas con expresiones SQL; la revisión documentada concluyó que los valores se enlazan mediante parámetros y que las partes dinámicas identificadas proceden de listas o cláusulas internas. Por tanto, esas alertas no se clasificaron automáticamente como inyección SQL confirmada.

Las restantes alertas se relacionaron principalmente con `assert`, imports/invocaciones de `subprocess` con listas y sin shell, y uso de XML para generación o serialización. El detalle y la justificación se conservan en el CSV de triaje.

**Evidencias:** `docs/06-evidencias/documentacion-seguridad-2026-11-20/bandit.json` y `bandit-triaje.csv`.

### 4.2. pip-audit

pip-audit 2.10.2? No. La versión registrada en la evaluación inicial fue **2.10.1**. En esa ejecución se auditaron siete paquetes del inventario de ejecución y cuatro herramientas adicionales del inventario de pruebas. No se reportaron avisos de vulnerabilidades para las versiones consultadas en PyPI en la fecha de la evaluación.

La ausencia de avisos en esa consulta no garantiza que no existan vulnerabilidades desconocidas, problemas en componentes nativos o riesgos en versiones futuras. Los inventarios representan las versiones evaluadas y deben actualizarse cuando cambien las dependencias o el entorno.

**Evidencias:** `docs/08-seguridad/inventario-produccion.txt`, `inventario-pruebas.txt` y los JSON de dependencias en `docs/06-evidencias/documentacion-seguridad-2026-11-20/`.

### 4.3. Pruebas de aplicación y navegador

La validación posterior a la remediación, registrada el 20 de noviembre de 2026, documenta:

- 334 casos Python/API y recuperación aprobados.
- 44 recorridos de navegador aprobados mediante Playwright y Chromium Headless Shell.
- Pruebas locales de compra con HTTPS y CSP, verificación telefónica, confirmación y recorrido hasta entregado.
- Pruebas de sesión y TLS con Gunicorn de dos workers en loopback.
- Inspección de cinco scripts de instalación de navegadores y auditoría de dependencias.

La descarga del navegador recomendado por Playwright devolvió HTTP 403 desde su CDN en ese entorno; para los recorridos se utilizó explícitamente un binario local mediante `CHROMIUM_BIN`. El dominio y certificado de producción requieren verificación en el despliegue real.

**Evidencia:** `docs/06-evidencias/remediacion/validacion.md`, `python.txt`, `chromium.txt`, `instaladores.json` y `dependencias.json`.

## 5. Hallazgos identificados y tratamiento

La línea base del 20 de noviembre registró cinco hallazgos de seguridad (SEC-01 a SEC-05) y dos observaciones (OBS-01 y OBS-02). Las correcciones posteriores y su retest se documentan en `docs/08-seguridad/REMEDIACION.md`.

| ID | Hallazgo de la línea base | Riesgo inicial | Tratamiento documentado | Estado registrado |
|---|---|---|---|---|
| SEC-01 | Clave operativa compartida, privilegio global y falta de atribución individual. | Medio / P1 | Cuentas personales, roles y sucursal, autorización por operación, revocación de sesiones y auditoría del actor. | Corregido y verificado localmente. |
| SEC-02 | Reservas públicas sin verificar el contacto ni limitar nuevas confirmaciones. | Medio / P1 | Verificación telefónica con código temporal, cupos, límites por origen y teléfono, idempotencia y vencimiento total. | Corregido y verificado localmente. |
| SEC-03 | Ausencia de limitación de intentos de acceso. | Medio / P1 | Ventanas de intentos compartidas entre procesos y respuesta HTTP 429 con Retry-After al superar el límite. | Corregido y verificado localmente. |
| SEC-04 | Endurecimiento incompleto de cookies y cabeceras para despliegue. | Medio / P1 | Perfil de producción HTTPS, cookie Secure/HttpOnly/SameSite, HSTS, CSP y host explícito. | Corregido y verificado en entorno local. |
| SEC-05 | Instaladores macOS de Playwright omitían la validación TLS en descargas. | Medio / P2 | Actualización de Playwright y revisión de los cinco instaladores afectados. | Corregido y verificado mediante inspección y regresión. |
| OBS-01 | Secreto de sesión generado por instancia. | Observación | Secreto persistente y compartido entre workers según el perfil de despliegue documentado. | Corregido y verificado localmente. |
| OBS-02 | Validaciones de herramientas basadas en `assert`. | Observación | Sustituir validaciones críticas por errores explícitos, incluso con `python -O`. | Abierto; requiere seguimiento. |

### 5.1. SEC-01 — Identidad y mínimo privilegio

La línea base identificó que una clave operativa compartida permitía acceso global sin atribución individual. La remediación documentada incorpora cuentas personales con contraseñas protegidas mediante scrypt, permisos por rol y sucursal, revocación de sesiones y auditoría de escrituras.

La verificación registrada utilizó dos cuentas de sucursales diferentes y una cuenta central. Se comprobó el acceso autorizado, el rechazo de accesos cruzados, la atribución en auditoría y la revocación.

### 5.2. SEC-02 — Reservas y abuso de disponibilidad

La línea base reprodujo confirmaciones repetidas con identificadores distintos que podían mantener reservas activas de stock sin verificar la propiedad del contacto. La corrección solicita una llamada, vincula un código temporal al teléfono y al pedido, limita intentos y nuevas solicitudes, y aplica cupos dentro de la transacción de reserva.

La remediación también establece un plazo total para las asignaciones pendientes y conserva idempotencia y recuperación de inventario. Los criterios y resultados detallados se encuentran en el informe de remediación.

### 5.3. SEC-03 — Limitación de intentos

La corrección documentada aplica ventanas de cinco minutos, límites por usuario y dirección de origen, compartidos entre procesos. Al superar el umbral, la aplicación responde HTTP 429 e informa el tiempo de espera mediante `Retry-After`.

La evidencia indica que el límite se comparte entre dos instancias, permite acceso a otra cuenta dentro del límite general y se recupera al finalizar la ventana.

### 5.4. SEC-04 — Transporte, cookies y cabeceras

La remediación incorpora un perfil de producción que exige HTTPS y host explícito, utiliza un secreto de firma persistente y configura cookies Secure, HttpOnly y SameSite=Strict, además de HSTS y CSP. El modo de desarrollo mantiene el acceso restringido a loopback.

Se verificaron localmente el rechazo de host/HTTP, la continuidad de sesión entre workers y las cabeceras. La configuración del dominio real debe validarse antes de publicar el servicio.

### 5.5. SEC-05 — Instaladores de Playwright

La línea base identificó cinco scripts macOS que utilizaban `curl -k`, lo que omite la validación del certificado TLS. La remediación actualizó Playwright a una versión que incorpora el cambio correctivo y revisó los cinco archivos del paquete instalado. La verificación fue por inspección de los scripts y regresión; no se ejecutaron los instaladores inseguros.

### 5.6. OBS-02 — Validaciones con assert

La observación permanece abierta porque algunas validaciones de herramientas pueden omitirse al ejecutar Python con optimización (`python -O`). Deben sustituirse por excepciones o comprobaciones explícitas y probarse tanto en modo normal como optimizado. No se debe confundir esta observación de herramientas con una vulnerabilidad confirmada de autorización HTTP.

## 6. Referencia OWASP Top 10

La siguiente tabla relaciona los riesgos del sistema con categorías OWASP Top 10 (2021). Se utiliza como marco de referencia, no como certificación ni como afirmación de que todas las categorías estén presentes.

| Categoría OWASP | Relación con el proyecto | Control o evidencia |
|---|---|---|
| A01: Broken Access Control | Acceso operativo global y separación de permisos por sucursal. | SEC-01; cuentas, roles, autorización y pruebas de acceso cruzado. |
| A02: Cryptographic Failures | Protección de contraseñas, secretos y transporte. | Hash scrypt, secreto persistente y perfil HTTPS. |
| A03: Injection | Consultas SQL y entradas de API. | Revisión B608, parámetros SQL y validación de datos. |
| A04: Insecure Design | Abuso de reservas y lógica de disponibilidad. | SEC-02; verificación, cupos, límites e idempotencia. |
| A05: Security Misconfiguration | Cookies, CSP, HSTS, TLS y host de despliegue. | SEC-04; perfil local y perfil de producción documentados. |
| A06: Vulnerable and Outdated Components | Dependencias Python y herramientas de prueba. | pip-audit e inspección de Playwright. |
| A07: Identification and Authentication Failures | Identidad individual y resistencia a intentos repetidos. | SEC-01 y SEC-03. |
| A08: Software and Data Integrity Failures | Integridad de precios, pedidos, reservas e inventario. | Pruebas de lógica de negocio, transacciones e idempotencia. |
| A09: Security Logging and Monitoring Failures | Atribución de acciones y registro de escrituras. | Auditoría del actor en SEC-01; monitoreo de despliegue como actividad operativa. |
| A10: Mishandling of Exceptional Conditions | Manejo de límites, conflictos y errores. | Respuestas HTTP controladas y validaciones; seguimiento de OBS-02. |

## 7. Medidas preventivas y recomendaciones

1. Mantener las cuentas personales y los permisos mínimos por sucursal; revisar periódicamente usuarios y sesiones.
2. Proteger los secretos de sesión y credenciales mediante configuración segura o un gestor de secretos; nunca incorporarlos al repositorio.
3. Mantener HTTPS, cookies seguras, CSP, HSTS y hosts permitidos en el despliegue de producción.
4. Conservar las consultas SQL parametrizadas y validar las entradas de todas las rutas de API.
5. Mantener límites de reservas y de intentos, sin impedir injustificadamente operaciones legítimas.
6. Ejecutar Bandit y pip-audit cuando cambie el código o las dependencias, revisando y clasificando cada alerta.
7. Sustituir los `assert` utilizados como validaciones críticas en herramientas y verificar el comportamiento con `python -O`.
8. Repetir pruebas de regresión de pedidos, precios, reservas e inventario después de cualquier corrección de seguridad.
9. Verificar TLS, certificado, cabeceras y configuración del dominio en el entorno real antes de publicar.
10. Mantener los reportes y evidencias sin datos personales, tokens, contraseñas ni secretos.

## 8. Evidencias y trazabilidad

Los resultados detallados se conservan en los siguientes archivos del repositorio:

| Evidencia | Ubicación |
|---|---|
| Análisis inicial de vulnerabilidades | `docs/08-seguridad/ANALISIS_VULNERABILIDADES.md` |
| Metodología y comandos reproducibles | `docs/08-seguridad/METODOLOGIA.md` |
| Registro de hallazgos | `docs/08-seguridad/HALLAZGOS.csv` |
| Plan de remediación | `docs/08-seguridad/PLAN_REMEDIACION.md` |
| Correcciones y retest | `docs/08-seguridad/REMEDIACION.md` |
| Reporte Bandit y triaje | `docs/06-evidencias/documentacion-seguridad-2026-11-20/` |
| Resultados posteriores a remediación | `docs/06-evidencias/remediacion/` |
| Pruebas automatizadas | `tests/` y `tests/e2e/` |

Las evidencias se deben conservar como registros de ejecuciones reales. No se deben crear reportes ficticios ni marcar una prueba como aprobada si no existe una salida verificable.

## 9. Actividades pendientes y riesgos residuales

- Resolver OBS-02 sustituyendo las validaciones críticas basadas en `assert` y ejecutando las herramientas con y sin optimización de Python.
- Verificar el certificado, dominio, terminación TLS y cabeceras en el entorno de despliegue real.
- Mantener actualizado el inventario de dependencias y repetir Bandit y pip-audit ante cambios relevantes.
- Revisar periódicamente usuarios, roles, revocaciones y registros de auditoría.
- Repetir la regresión de seguridad y funcional después de cambios en autenticación, reservas, inventario o API.

Los hallazgos SEC-01 a SEC-05 y OBS-01 figuran como corregidos y verificados localmente en los registros de remediación. Esta condición no sustituye la validación del despliegue real. OBS-02 permanece abierto.

## 10. Conclusiones

La evaluación documentada permitió identificar riesgos relacionados con identidad y privilegios, abuso de reservas, intentos de acceso, configuración de transporte y descarga de herramientas de prueba. El repositorio conserva tanto la línea base como el plan de corrección y las evidencias de retest, lo que permite seguir la evolución de cada hallazgo.

Los registros posteriores a la remediación muestran 334 pruebas Python/API y recuperación aprobadas, 44 recorridos de navegador aprobados y verificaciones locales de HTTPS, cookies y cabeceras. Bandit y pip-audit aportan análisis complementarios, pero sus resultados deben interpretarse con el triaje y el alcance descritos.

En consecuencia, los cinco hallazgos SEC-01 a SEC-05 y la observación OBS-01 se registran como corregidos y verificados localmente. La observación OBS-02 y la validación del entorno de producción continúan pendientes. La seguridad debe mantenerse como una actividad continua, con auditorías periódicas, revisión de cambios y evidencias reproducibles.

## 11. Control de ejecución y aceptación

| Criterio de aceptación del Issue #68 | Estado documentado | Referencia |
|---|---|---|
| Revisión del código y análisis de seguridad | Registrado | Análisis inicial y metodología. |
| Ejecución y documentación de Bandit | Registrado | JSON y triaje de alertas. |
| Ejecución y documentación de pip-audit | Registrado | Inventarios y JSON de dependencias. |
| Evaluación dinámica local autorizada | Registrada parcialmente dentro del alcance local | Validación de remediación; no es auditoría de infraestructura pública. |
| Hallazgos con descripción, impacto y criticidad | Registrado | HALLAZGOS.csv e informe inicial. |
| Medidas correctivas y retest | Registrados para SEC-01 a SEC-05 y OBS-01 | REMEDIACION.md y evidencias de remediación. |
| Riesgos pendientes documentados | Registrado | OBS-02 y sección 9 de este informe. |
| Informe y evidencias disponibles en el repositorio | Preparado para revisión | Este documento y rutas de evidencia indicadas. |
| Referencia OWASP Top 10 | Incluida | Sección 6. |

**Responsable de documentación:** Anderson Delerna  
**Actividad:** DOC-09 – Realizar y documentar la evaluación de vulnerabilidades y seguridad del software  
**Seguimiento:** [Issue #68](https://github.com/seale-code/Ingenieria-de-software/issues/68)
