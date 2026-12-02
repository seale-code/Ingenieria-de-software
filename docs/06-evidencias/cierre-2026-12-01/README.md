# Pruebas del producto y evidencias Scrum

**Sebastián Calderón · DOC-06 · 1 de diciembre de 2026, hora de Lima.** Versión comprobada `8f9c5c5` de la rama principal. El [registro de ejecución](resultados.json) contiene los casos que se ejecutaron, el resumen de cada suite y la salida de los recorridos funcionales.

**Resultado de la ejecución:** 334 pruebas de Python/API aprobadas en 4,383 s y 44 recorridos de Chromium aprobados en 56,252 s.

## Plan de pruebas y resultados

Se usaron bases SQLite temporales, la API local, Python 3.12.16, Flask 3.1.3, Playwright 1.65.2 y Chromium Headless Shell. Se ejecutaron las suites completas de Python y navegador en procesos separados. Para aprobar cada recorrido se exigió que el estado del pedido y el efecto en inventario coincidieran. Una captura acredita lo que muestra la pantalla. Los registros de pruebas comprueban persistencia y reglas.

| Etapa y caso | Condición que se comprueba | Resultado y evidencia |
|---|---|---|
| S1. Consultar el catálogo | Filtrar por nombre, sede y disponibilidad devuelve únicamente los productos compatibles. | [Casos del catálogo](../../05-pruebas/S1-10-casos-prueba-catalogo.md), [informe de S1](../2026-10-29_sebastian-s1-validacion.md) y [captura](../mvp-web-integrado-2026-11-12/catalogo-1366.png). |
| S2. Confirmar el pedido | Confirmar dos unidades de cinco deja tres disponibles. Reenviar la confirmación conserva el pedido. | Recorrido MVP reproducido. [Casos del pedido](../../05-pruebas/S2-05-casos-prueba-pedidos.md), [formulario](../s2-willy/formulario-1366.png) y [resumen móvil](../s2-willy/resumen-390.png). |
| S3. Preparar, despachar y entregar | La compra avanza a ENTREGADO. La cancelación libera reservas y la incidencia guarda la resolución. | El recorrido MVP devolvió integridad correcta, incidencia resuelta y reserva liberada. [Panel del pedido entregado](../mvp-web-integrado-2026-11-12/operaciones-entregado.png). |
| Ampliación logística. Reasignar dos unidades | Si Miraflores no atiende, San Isidro entrega el mismo pedido y el despacho genera una sola salida. | Reproducido con una salida, integridad y claves foráneas correctas. [Caso histórico e inventario por sede](../2026-11-16_logistica-sucursales.md). |
| Operación y privacidad | Una cuenta de sede accede a sus pedidos y la central coordina las sedes. Una cuenta de otra sede recibe una denegación. | Caso `test_sucursal_central_revocacion_auditoria` en el registro. [Correcciones y controles](../../08-seguridad/REMEDIACION.md). |

Las suites históricas ejercitan también contratos de los primeros sprints mediante entornos de prueba. Los casos comerciales y de remediación comprueban el arranque y los controles actuales. El [registro de criterios por HU](../../01-requisitos/TRAZABILIDAD_IMPLEMENTACION.csv) distingue 14 implementados, 10 adaptados, 10 parciales y 12 pendientes. El verificador contó 46 criterios y 37 referencias a pruebas, con cero errores de referencia. La revisión del equipo determina la aceptación de cada adaptación.

### Reproducción

Desde la raíz, con las dependencias de `requirements-test.txt` instaladas y Chromium disponible para Playwright. Para usar un binario ya instalado, definir `CHROMIUM_BIN` con su ruta.

```bash
python -m unittest discover -s tests -v
python -m unittest discover -s tests/e2e -v
python -m scripts.validar_mvp
python -m scripts.validar_logistica
python -m scripts.verificar_documentacion
```

### Defectos e impedimentos registrados

| Observación inicial | Corrección o decisión | Comprobación |
|---|---|---|
| El catálogo seguía ofreciendo cinco unidades tras reservar dos. | La consulta descuenta reservas activas. [PR #48](https://github.com/seale-code/Ingenieria-de-software/pull/48). | [Fallo original y corrección](../2026-11-11_validacion-mvp-sprint-3.md). En esta ejecución quedaron tres disponibles. |
| Las reservas podían permanecer asignadas a una sede que no aceptaba. | El supervisor reasigna o cancela y libera el stock. [PR #56](https://github.com/seale-code/Ingenieria-de-software/pull/56). | Reasignación, entrega y procesamiento de un vencimiento en el registro adjunto. |
| El panel compartía identidad entre operadores. | Cuentas personales, alcance por sucursal y auditoría. [PR #58](https://github.com/seale-code/Ingenieria-de-software/pull/58). | Prueba de permisos entre sedes y revocación aprobada. |

## Evidencias Scrum por sprint

| Sprint | Planificación y seguimiento documentados | Review y retrospectiva |
|---|---|---|
| 1 | [Sprint Backlog](../../07-scrum/SPRINT_BACKLOG_1.md) y [captura del tablero](../../07-scrum/tablero-kanban-sprint-1.png). El repositorio conserva un [enlace al video de interfaz](https://drive.google.com/drive/folders/1M6RO5HYMjVi66LOGRVUn8_caUigZFd_V). | El enlace identifica material de interfaz. La fecha, asistencia y decisiones de las reuniones requieren evidencia del equipo. |
| 2 | [Plan del sprint](../../../sprint-2/02-sprint-planning/SPRINT_BACKLOG.md) y [formato Daily](../../../sprint-2/03-daily-scrum/REGISTRO_DAILY.md). El registro cita trabajo técnico de Josué. | Los documentos de [Review](../../../sprint-2/02-sprint-planning/SPRINT_REVIEW.md) y [retrospectiva](../../../sprint-2/04-sprint-retrospective/ACTA_RETROSPECTIVA.md) conservan campos de plantilla. |
| 3 | El [registro del sprint](../../../sprint-3/README.md) reúne responsables, issues y evidencias de integración. | Se conservan el [guion](../../../sprint-3/DEMO_MVP.md) y resultados del incremento. La aprobación y los acuerdos requieren acta o grabación identificable. |

### Reunión de coordinación del equipo por Zoom

Sebastián aportó al expediente de trabajo una captura de Zoom. El equipo conserva la imagen como evidencia privada para la revisión del curso.

| Fuente de asistencia | Participantes |
|---|---|
| Nombres visibles en la captura | Sebastián Calderón, Willy Ccatamayo, César Milla y Anderson Delerna. |
| Confirmación de Sebastián Calderón | Josué Mogollón también asistió. Su recuadro no aparece en la captura aportada. |

Sebastián compartió la evidencia el 1 de diciembre de 2026. La fecha de la sesión, el sprint, el tipo de ceremonia y los acuerdos están por confirmar.

**Para cerrar la issue #65**, el equipo puede aportar por reunión la fecha, participantes, decisión y enlace a la evidencia original. Para la retrospectiva hace falta además el acuerdo de mejora y quién lo asumió. Como mejora de proceso, adjuntar esa información al tablero el mismo día de cada ceremonia.
