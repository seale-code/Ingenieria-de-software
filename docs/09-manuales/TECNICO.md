# Manual técnico — esquema v6 y controles de seguridad

[Manual de usuario](USUARIO.md) · [Datos](../03-diagramas/MODELO_DATOS.md) · [Validación](../05-pruebas/VALIDACION_V6.md)

**DOC-07 · Proyecto académico UPCH · 1 de diciembre de 2026.** Base revisada: `294cae2`. Documento para revisión del equipo.

## Arquitectura y tecnologías

Monolito modular: el navegador usa HTML, CSS y JavaScript sin un framework frontend; Flask sirve los archivos y una API JSON. Los servicios Python implementan las reglas de negocio y SQLite conserva el estado. El supervisor de reservas se ejecuta independientemente de la interacción del navegador.

| Tecnología | Función |
|---|---|
| Python 3.10+ | Entorno de ejecución |
| Flask 3.1.3 | Servidor web y API |
| SQLite (biblioteca estándar) | Persistencia relacional |
| HTML, CSS, JavaScript | Tienda y panel |
| Gunicorn 27.0.1 | WSGI propuesto para producción Linux |
| unittest y Playwright 1.65.2 | Pruebas Python/API y navegador |
| Bandit 1.9.4 y pip-audit 2.10.1 | Evaluación de seguridad |

```mermaid
flowchart TD
    C[Cliente web] --> A[Flask: rutas y Blueprints]
    O[Panel de operaciones] --> A
    A --> B[Catálogo, comercio y pedidos]
    A --> L[Logística, inventario y reparto]
    A --> S[Seguimiento, identidad y soporte]
    B --> D[(SQLite)]
    L --> D
    S --> D
    V[Supervisor de vencimientos] --> D
```

Consulta el [modelo UML implementado](../03-diagramas/uml/as-is/README.md) y el [diagrama de clases](../03-diagramas/CLASES_BACKEND.md).

### Estructura de carpetas

| Ruta | Contenido |
|---|---|
| `src/frontend/` | Páginas, estilos, JavaScript e imágenes |
| `src/backend/` | Aplicación Flask, servicios y reglas de negocio |
| `src/database/` | Esquema, migraciones y catálogo inicial |
| `scripts/` | Arranque, supervisión, respaldo y validadores |
| `tests/`, `tests/e2e/` | Regresión Python/API y navegador |
| `docs/` | Requisitos, diseño, evidencias y manuales |
| `sprint-1/`, `sprint-2/`, `sprint-3/` | Entregables históricos del equipo |

Punto de entrada: [app.py](../../src/backend/app.py). Los servicios de [integración de pedidos](../../src/backend/pedidos_integracion.py), [logística](../../src/backend/logistica.py), [inventario](../../src/backend/inventario.py) y [reparto](../../src/backend/reparto_integrado.py) gestionan el ciclo de pedido. La capa de [persistencia](../../src/database/database.py) valida la versión y activa las claves foráneas.

## Instalar e iniciar

Requisitos: Python 3.10 o superior, pip y acceso al repositorio. Desde la carpeta `Ingenieria-de-software`:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m scripts.iniciar_tienda
```

Abrir `http://127.0.0.1:5000/` y `/operaciones`. Antes de operar, crea una cuenta personal y prepara la atención de llamadas siguiendo la [guía de operación segura](../08-seguridad/REMEDIACION.md).

La base persistente predeterminada es `data/inkafarma-comercial.sqlite3`. El arranque crea/migra hasta v6, inicializa el módulo de pedidos y agrega solo registros iniciales ausentes. No restablece stock, precios ni pedidos. Los fixtures antiguos `DEMO-*` son exclusivos de pruebas y comandos anteriores.

```bash
python -m scripts.iniciar_tienda --db data/otra-tienda.sqlite3 --port 5001
python -m scripts.iniciar_tienda --reserva-minutos 30
```

El segundo comando cambia el plazo de asignaciones futuras; las ya creadas conservan su límite. Las bases ajenas/versiones no admitidas se rechazan sin recrearlas. Hacer respaldo antes de una migración de una base operada.

## Base de datos

| Versión | Contenido incorporado |
|---|---|
| v1 | Productos, categorías, sucursales e inventario |
| v2 | Pedidos, líneas y reservas |
| v3 | Repartidores, entregas e historial |
| v4 | Incidencias |
| v5 | Catálogo comercial, datos de entrega e importes |
| v6 | Historial de asignaciones, plazos y movimientos de inventario |

El arranque actual incorpora además tablas de identidad, auditoría, verificación y límites persistentes. Las migraciones están en [src/database/migrations](../../src/database/migrations). Consultar el [modelo relacional](../03-diagramas/ER_SQLITE.md) y el [diccionario de datos](../03-diagramas/DICCIONARIO_DATOS_V6.md).

Las reservas se crean con transacciones de escritura; las consultas calculan disponible = físico − reservado. El despacho registra la salida de cada reserva una sola vez. Los reintentos, ajustes e historial se controlan mediante reglas de consistencia e identificadores de operación. No editar directamente la base en operación.

## API REST

Las rutas devuelven JSON y deben utilizarse conforme al perfil y los permisos vigentes. Las operaciones internas requieren sesión personal; las escrituras autorizadas incluyen protección CSRF y validación del lado servidor.

| Método | Ruta | Propósito |
|---|---|---|
| GET | `/api/contexto` | Disponibilidad del panel |
| GET | `/api/filtros` | Categorías y sucursales |
| GET | `/api/catalogo` | Búsqueda y filtros |
| GET | `/api/productos/<codigo>/stock` | Stock por producto |
| GET | `/api/pedidos/opciones` | Opciones de entrega y productos |
| POST | `/api/pedidos/cotizacion` | Calcular cotización |
| POST | `/api/pedidos/verificacion` | Solicitar verificación telefónica |
| POST | `/api/pedidos` | Confirmar la compra |
| GET | `/api/seguimiento` | Consultar estado con código privado |
| GET / POST / DELETE | `/api/demo/sesion` | Consultar, iniciar y cerrar sesión |
| GET | `/api/demo/pedidos` | Bandeja de operaciones |
| GET | `/api/demo/pedidos/<id>` | Detalle según permisos |
| POST | `/api/demo/pedidos/<id>/acciones` | Acciones del ciclo de pedido |
| GET | `/api/demo/inventario` | Existencias y movimientos |
| POST | `/api/demo/inventario/movimientos` | Entrada o ajuste |
| POST | `/api/demo/reservas/procesar` | Revisión manual autorizada |
| POST | `/api/demo/pedidos/<id>/incidencias` | Registrar incidencia |
| POST | `/api/demo/incidencias/<id>/atender` | Actualizar incidencia |

El catálogo admite filtros `buscar`, `categoria`, `sucursal`, `solo_disponibles`. La aplicación web utiliza los contratos declarados en [app.py](../../src/backend/app.py), [pedidos_web.py](../../src/backend/pedidos_web.py), [seguimiento.py](../../src/backend/seguimiento.py), [operaciones_demo.py](../../src/backend/operaciones_demo.py) y [seguridad.py](../../src/backend/seguridad.py).

| Respuesta HTTP | Interpretación general |
|---|---|
| 200 / 201 / 202 | Consulta o acción aceptada según la ruta |
| 400 | Datos no válidos |
| 401 / 403 | Autenticación o permiso requerido |
| 404 | Recurso inexistente |
| 409 | Conflicto de negocio, actualizar antes de reintentar |
| 429 | Límite temporal; respetar la espera indicada |
| 503 | Servicio temporalmente indisponible |

## Diagrama de despliegue

```mermaid
flowchart LR
    U[Navegador cliente / operador] -->|HTTPS| W[Host Linux: Gunicorn + Flask]
    W --> D[(SQLite persistente)]
    T[Planificador de reservas] --> D
    W -. configuración protegida .-> K[Gestión de secretos y certificado]
    D --> R[Respaldo protegido]
```

Localmente, el servidor Flask escucha únicamente en loopback y el supervisor inicia junto con la tienda. El diagrama representa el perfil propuesto de despliegue, no infraestructura comercial ya habilitada. Para publicar se requiere aprovisionar host, certificado y secreto persistente por el responsable autorizado, configurar el supervisor y verificar el entorno real según la [guía de remediación](../08-seguridad/REMEDIACION.md).

## Supervisor de reservas

El arranque recomendado revisa inmediatamente y luego cada 30 s. Debe estar en ejecución para procesar vencimientos; al reiniciar atiende los plazos vencidos persistidos. Una aceptación al iniciar preparación excluye el pedido de los vencimientos automáticos.

Con un servidor WSGI independiente, planificar cada minuto un proceso sobre la misma base:

```bash
python -m scripts.procesar_reservas --db data/inkafarma-comercial.sqlite3
```

Cada lote procesa hasta 100 pedidos. No usar temporizadores del navegador como sustituto del supervisor. El [perfil HTTPS de producción](../08-seguridad/REMEDIACION.md) documenta Gunicorn, cuentas, certificado y secreto compartido entre workers.

## Respaldar y restaurar

Usar la API de copia de SQLite, no copiar a ciegas un archivo activo mientras tiene escrituras. Los respaldos contienen información de contacto: restringir acceso, conservarlos fuera de Git y definir retención con el responsable de los datos.

```bash
python -m scripts.respaldo_base crear --origen data/inkafarma-comercial.sqlite3 --destino data/respaldo-2026-11-20.sqlite3
python -m scripts.respaldo_base verificar --origen data/respaldo-2026-11-20.sqlite3
python -m scripts.respaldo_base restaurar --origen data/respaldo-2026-11-20.sqlite3 --destino data/recuperada.sqlite3
python -m scripts.iniciar_tienda --db data/recuperada.sqlite3
```

El destino debe ser nuevo: se rechaza la sobrescritura y la misma ruta. Se validan aplicación/versión, integridad y claves foráneas. Restaurar crea una base nueva; detener el servidor anterior antes de cambiar la operación a la recuperada y conservar el origen hasta validar la recuperación. Los nombres con espacios deben ir entre comillas.

La copia local no equivale a una política completa de recuperación ante pérdida del equipo. La periodicidad, copia externa, retención, responsables y tiempo de recuperación esperado requieren acuerdo operativo.

## Verificar y regenerar documentación

```bash
python -m pip install -r requirements-test.txt
python -m unittest discover -s tests -v
python -m playwright install chromium-headless-shell
python -m unittest discover -s tests/e2e -v
python -m scripts.validar_mvp
python -m scripts.validar_logistica
python -m scripts.medir_rendimiento --muestras 30
python -m scripts.generar_diccionario
python -m scripts.verificar_documentacion
```

Las pruebas y mediciones crean bases temporales, independientes de la base operativa. Los percentiles locales no son un SLA de Internet ni un benchmark de los sistemas reales de Inkafarma.

### Evidencias de validación

La ejecución registrada el 1 de diciembre sobre `8f9c5c5` informa 334 pruebas Python/API y 44 recorridos Chromium aprobados. Consulta [DOC-06 y resultados](../06-evidencias/cierre-2026-12-01/README.md). Son evidencias preexistentes, no pruebas repetidas con esta edición documental.

## Seguridad y mantenimiento

- Usar cuentas personales, permisos por sede y cierre de sesión. La central coordina el reparto y las incidencias.
- Mantener la verificación de contacto, protección de sesión, validación de solicitudes y auditoría de operaciones.
- Conservar contraseñas y secretos exclusivamente fuera del repositorio; restringir bases y copias de seguridad.
- Revisar dependencias y evidencias de remediación ante actualizaciones.
- No usar datos reales durante las pruebas. Antes de producción se requiere validar HTTPS en el dominio, copias externas, retención de datos y recuperación.

El workflow [CI](../../.github/workflows/ci.yml) ejecuta las pruebas Python/API y de navegador, los validadores del MVP y logística, y la verificación documental en cada pull request y actualización de `main`. Tras fusionar el workflow, revisar su primera ejecución en GitHub antes de configurarlo como protección obligatoria de rama.

## Repetir el análisis de seguridad

Ejecutar `python -m scripts.analizar_seguridad` para verificar los controles actuales en bases temporales. Consultar el [informe de remediación](../08-seguridad/REMEDIACION.md).
