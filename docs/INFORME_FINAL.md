# Inkafarma Delivery
## Coordinación de pedidos e inventario entre sucursales

**Ingeniería de Software · Universidad Peruana Cayetano Heredia**

**Equipo:** César Milla, Willy Ccatamayo, Josué Mogollón, Anderson Delerna y Sebastián Calderón.

**Consolidación:** Sebastián Calderón. **Corte:** 1 de diciembre de 2026. **Versión examinada:** [8f9c5c5](https://github.com/seale-code/Ingenieria-de-software/commit/8f9c5c50929684418d097069b8893e8871680f44). **Estado:** para revisión del equipo.

### Índice

1. [Problema y objetivos](#problema-y-objetivos)
2. [Organización del trabajo](#organización-del-trabajo)
3. [Requisitos y alcance](#requisitos-y-alcance)
4. [Diseño e implementación](#diseño-e-implementación)
5. [Gestión de cambios](#gestión-de-cambios)
6. [Validación y seguridad](#validación-y-seguridad)
7. [Conclusiones y revisión](#conclusiones-y-revisión)
8. [Referencias y anexos](#referencias-y-anexos)

### Problema y objetivos

Una unidad física ya reservada sigue en el local, pero ofrecerla a un segundo cliente genera una promesa que la sede quizá no pueda cumplir. Si la sede deja de atender, el pedido también puede quedar inmovilizado. El proyecto propone coordinar tres sucursales de Lima mediante una sola compra, desde la consulta de disponibilidad hasta la entrega. Los objetivos verificables son mostrar stock libre, elegir una sede que cubra toda la canasta y mantener un solo descuento por despacho.

### Organización del trabajo

| Incremento | Entrega funcional | Evidencia |
|---|---|---|
| Sprint 1 | Búsqueda y disponibilidad por sucursal conectadas a la API y a SQLite. | [Pruebas del catálogo](06-evidencias/2026-10-29_sebastian-s1-validacion.md) |
| Sprint 2 | Formulario con revisión, confirmación y reserva transaccional en una sede apta. | [Revisión integrada](06-evidencias/2026-10-30_revision-main-sprint-2.md) |
| Sprint 3 y ampliaciones | Preparación, seguimiento, reparto, atención de incidencias, catálogo comercial y reasignación. | [Recorrido web](06-evidencias/2026-11-12_mvp-web-integrado.md) y [logística](06-evidencias/2026-11-16_logistica-sucursales.md) |

El equipo usó Scrum como marco para organizar incrementos y el tablero para relacionar tareas con PR. MoSCoW ordena las prioridades propuestas del backlog. César trabajó las reglas de asignación y preparación, Willy la interfaz y el seguimiento, Josué la persistencia y el reparto, Anderson los servicios y las incidencias y Sebastián la integración y las pruebas. El [registro de cierre](07-scrum/ESTADO_CIERRE_SPRINTS.md) identifica qué decisiones de ceremonia requieren confirmación humana.

### Requisitos y alcance

La [matriz](01-requisitos/TRAZABILIDAD_IMPLEMENTACION.md) clasifica los 46 criterios de las 15 historias: 14 implementados, 10 adaptados, 10 parciales y 12 pendientes. HU03/CA3 pide una sede alternativa. La implementación conserva código, dirección e importes durante la reasignación. HU06/CA1 sigue pendiente: registrar una entrada en inventario aún no genera una alerta de reposición al cliente.

El catálogo contiene 16 referencias con fotos y precios locales. El sistema admite pago al recibir y usa el distrito como referencia para la asignación. La validación se realizó con información del proyecto. No contamos con datos de explotación de Inkafarma para estimar ahorros, disminución de reclamos o tiempos reales de reparto.

### Diseño e implementación

El navegador presenta la tienda, el seguimiento por código y el panel de operaciones. Flask recibe las solicitudes y valida precios, permisos y transiciones. SQLite almacena el pedido, sus líneas, las reservas, las asignaciones y los movimientos. Al confirmar, el servidor registra la cotización y la reserva en una transacción. En el despacho registra una única salida, incluso si se repite la orden.

El [modelo del sistema implementado](03-diagramas/uml/as-is/Inkafarma-AS-IS.pdf) contiene 17 diagramas: casos de uso y componentes generales, más actividades, secuencia y colaboración para cinco grupos de historias. Se conserva por separado el [diseño objetivo](03-diagramas/uml/Inkafarma-modelo-UML.pdf). El [modelo de datos](03-diagramas/MODELO_DATOS.md) y el [diccionario v6](03-diagramas/DICCIONARIO_DATOS_V6.md) describen la base logística. La remediación posterior añadió persistencia para cuentas, verificaciones, plazos y auditoría. La actualización de UML para reflejar esos controles está en revisión en el [PR #72](https://github.com/seale-code/Ingenieria-de-software/pull/72).

La operación interna tiene una entrada existente en `/operaciones`. La central coordina sedes. Cada cuenta de sucursal consulta su bandeja, atiende asignaciones y registra movimientos en su sede. El panel permite seguir preparación, despacho, entrega y atención de incidencias. Los manuales de [usuario](09-manuales/USUARIO.md) y [operación técnica](09-manuales/TECNICO.md) describen el recorrido.

### Gestión de cambios

SC-INK-001 añadió el texto «Buscar producto» a la lupa del catálogo. El expediente incluye la [solicitud](10-gestion-cambios/SOLICITUD_CAMBIO_001.md), la [evaluación de impacto](10-gestion-cambios/EVALUACION_IMPACTO.md), el [proceso BPMN](10-gestion-cambios/PROCESO_GESTION_CAMBIOS.pdf) y la [validación](10-gestion-cambios/VALIDACION_CAMBIO_001.md). La regresión específica registró 8/8 pruebas. Josué documentó la aprobación después de la implementación local. GitHub registra el [PR #73 integrado](https://github.com/seale-code/Ingenieria-de-software/pull/73), mientras la ficha conserva verificaciones específicas parciales. La revisión del expediente debe conciliar ambas fuentes.

### Validación y seguridad

El 1 de diciembre se ejecutaron sobre la versión indicada **334 pruebas de Python/API y recuperación y 44 recorridos de Chromium**. Ambas suites terminaron en OK. La confirmación duplicada conservó un pedido, la cancelación liberó la reserva y el recorrido de entrega terminó en ENTREGADO. En la prueba logística, Miraflores liberó las unidades y San Isidro entregó el mismo pedido. El inventario contabilizó una salida y la comprobación de integridad fue satisfactoria. El [PR de evidencias #75](https://github.com/seale-code/Ingenieria-de-software/pull/75/files) incluye los casos ejecutados y los resultados reproducibles de la [tarea #65](https://github.com/seale-code/Ingenieria-de-software/issues/65). Como antecedente, el [ensayo local de rendimiento](06-evidencias/documentacion-seguridad-2026-11-20/rendimiento.json) midió un percentil 95 de 4,351 ms en 30 consultas del catálogo.

| Hallazgo del análisis | Corrección verificada en el proyecto |
|---|---|
| Clave operativa compartida | Identidad individual, permisos por sede, revocación y registro de acciones. |
| Reservas sin verificar el contacto | Llamada saliente, código de verificación, límite de pedidos y vencimiento global. |
| Intentos de acceso sin límite en la aplicación | Límites persistentes compartidos por las instancias del servicio. |
| Sesión y transporte con protección insuficiente para publicación | Perfil HTTPS, cookies protegidas y cabeceras verificadas localmente. |
| Instaladores de prueba que omitían la validación de certificados | Actualización de Playwright e inspección de los cinco instaladores afectados. |

El [informe inicial](08-seguridad/ANALISIS_VULNERABILIDADES.md) documenta alcance, método y hallazgos. El [registro posterior](06-evidencias/remediacion/validacion.md) conserva el resultado de los controles. La configuración del dominio y su certificado debe validarse en el entorno donde se despliegue.

### Conclusiones y revisión

El recorrido principal resuelve dos problemas comprobables: la reserva reduce la disponibilidad inmediatamente y una sede alternativa puede completar el mismo pedido sin duplicar la salida de inventario. El equipo puede presentar ambas propiedades con las pruebas enlazadas. Para esta entrega se recomienda demostrar las funciones internas desde el panel actual. Si aparece otra necesidad administrativa, conviene registrar su usuario, decisión y criterio de aceptación en el backlog antes de ampliar el alcance.

Antes de aprobar el informe, corresponde incorporar la revisión de modelos y trazabilidad ([#63](https://github.com/seale-code/Ingenieria-de-software/issues/63), [#64](https://github.com/seale-code/Ingenieria-de-software/issues/64)), manuales ([#66](https://github.com/seale-code/Ingenieria-de-software/issues/66)) y seguridad ([#68](https://github.com/seale-code/Ingenieria-de-software/issues/68)), y acreditar las ceremonias en #65. La aprobación final del equipo se registra en el PR de [#67](https://github.com/seale-code/Ingenieria-de-software/issues/67).

### Referencias y anexos

- Schwaber y Sutherland. [La Guía Scrum](https://scrumguides.org/scrum-guide.html). Agile Business Consortium. [Priorización MoSCoW](https://www.agilebusiness.org/dsdm-project-framework/moscow-prioritisation.html).
- OWASP. [Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/) y [Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/), referencias de la [metodología del proyecto](08-seguridad/METODOLOGIA.md).
- Anexos del equipo: [historias vigentes](02-historias-usuario/HISTORIAS_ACTUALIZADAS.md), [trazabilidad por criterio](01-requisitos/TRAZABILIDAD_IMPLEMENTACION.csv), [captura de operación](06-evidencias/mvp-web-integrado-2026-11-12/operaciones-entregado.png), [captura del carrito](06-evidencias/tienda-comercial-2026-11-13/carrito-1440.png) y [fuentes del catálogo](CATALOGO_COMERCIAL.md).
