# Manual de usuario y operaciones

**DOC-07 · Proyecto académico UPCH · 1 de diciembre de 2026.** Versión de aplicación: v6 con remediación de seguridad (base `294cae2`). [Inicio](../../README.md) · [Manual técnico](TECNICO.md).

## Antes de comenzar

Inkafarma Delivery es una propuesta académica de compra a domicilio y coordinación entre Miraflores, San Isidro y Santiago de Surco. Para el cliente no se requiere una cuenta registrada; sí un celular que pueda recibir una llamada. Para operar se necesita una cuenta personal asignada por el responsable técnico.

Abre la dirección facilitada por el equipo. En la instalación local es `http://127.0.0.1:5000/`. Si aún no tienes la aplicación instalada, consulta el [manual técnico](TECNICO.md).

Las imágenes de esta guía reutilizan evidencias del MVP de noviembre; son ilustrativas de los recorridos y pueden diferir ligeramente de la interfaz actual. No constituyen nuevas capturas de validación del 1 de diciembre.

## Comprar

![Portada de la tienda con buscador y categorías](../06-evidencias/tienda-comercial-2026-11-13/tienda-1440.png)

*Figura 1. Catálogo comercial de referencia, noviembre de 2026.*

1. Abrir la tienda y buscar por nombre/marca o elegir categoría. Consultar disponibilidad por sucursal; la disponibilidad ya descuenta reservas activas.
2. Agregar productos al carrito y ajustar cantidades. El carrito conserva productos/cantidades en el navegador; los datos de contacto se completan al confirmar.

   ![Carrito con cantidades y resumen](../06-evidencias/tienda-comercial-2026-11-13/carrito-1440.png)

   *Figura 2. Carrito comercial de referencia.*

3. Continuar al pedido. Completar nombre, celular, dirección y distrito de entrega; revisar productos, subtotal, envío y total en soles.
4. Pulsa **Solicitar llamada**, espera el contacto del equipo e introduce el código comunicado antes de confirmar. Revisa el total una última vez.
5. Confirmar. Si cambió el precio, revisar el resumen actualizado. Si falta stock completo o capacidad, corregir la selección; el sistema no registra una compra parcial.
6. Guardar el código privado recibido. El método disponible es pago al recibir; la pantalla de confirmación no acredita un pago electrónico.

La asignación utiliza disponibilidad, capacidad y distancia al centro del distrito. La sucursal mostrada puede cambiar si no puede atender o no acepta a tiempo; el código y los importes confirmados se conservan.

Al revisar la compra, pulsa **Solicitar llamada**. El equipo llama a tu celular y te comunica un código de ocho dígitos. Introdúcelo antes de confirmar. El código vence a los diez minutos.

![Resumen del pedido en móvil](../06-evidencias/s2-willy/resumen-390.png)

*Figura 3. Resumen de compra del Sprint 2; la verificación telefónica se incorporó después.*

![Confirmación comercial](../06-evidencias/tienda-comercial-2026-11-13/pedido-confirmado.png)

*Figura 4. Pantalla de confirmación de referencia; guarda tu propio código de pedido, no el de una captura.*

## Seguir el pedido

Abrir Seguimiento e introducir el código completo. Consultar estado, sucursal, historial y cambios de atención. Actualizar para ver avances. El código permite la consulta y debe conservarse privado; no se publican nombre, teléfono o dirección.

![Seguimiento del pedido comercial](../06-evidencias/tienda-comercial-2026-11-13/seguimiento-comercial.png)

*Figura 5. Consulta de seguimiento por código.*

| Estado | Qué significa |
|---|---|
| Registrado / Asignado | Se recibió el pedido y una sucursal lo atenderá. |
| En preparación | La sucursal aceptó y está preparando los productos. |
| Preparado | Está listo para asignar el reparto. |
| En camino | Salió de la sucursal hacia el domicilio. |
| Entregado | Se confirmó la recepción. |
| Cancelado | La atención terminó sin entrega; si no hubo despacho, se liberan las reservas. |

Ante una confirmación con respuesta incierta, usar **Comprobar confirmación** para recuperar el mismo pedido. Evitar crear una solicitud diferente hasta comprobar su resultado.

## Acceder a operaciones

Abrir `/operaciones` e iniciar sesión con el usuario y contraseña personales. Una cuenta de sucursal atiende sus pedidos e inventario. La central coordina las sedes y el reparto. Cerrar sesión al terminar.

| Perfil | Acciones |
|---|---|
| Personal de sucursal | Consultar pedidos de su sede; preparar, marcar listo o rechazar la asignación; consultar y registrar entradas/ajustes en su inventario. |
| Central | Coordinar todas las sedes, gestionar preparación, asignar repartidor, registrar salida y entrega, cancelar cuando corresponda, atender incidencias y revisar vencimientos. |

![Panel de operaciones tras una entrega](../06-evidencias/mvp-web-integrado-2026-11-12/operaciones-entregado.png)

*Figura 6. Panel histórico de operaciones; el acceso actual utiliza cuentas personales.*

### Preparar y entregar

1. Elegir el pedido de la bandeja y comprobar productos/cantidades.
2. Pulsar **Iniciar preparación** antes del límite mostrado. Esa acción acepta la atención y detiene su vencimiento automático.
3. Verificar productos y marcar preparado. La central asigna un repartidor activo de la lista disponible; no es un registro de repartidores por parte del cliente.
4. La central debe registrar salida solo al iniciar el reparto: fecha, estado y consumo del stock se guardan juntos.
5. La central confirma entrega cuando se recibe el pedido. Repetir la misma salida/recepción no duplica sus efectos.

Una pantalla desactualizada puede ser rechazada si cambió la sucursal: actualizar antes de actuar. El pedido no puede saltar directamente de asignado a preparado ni cancelarse después de salir.

### Si la sucursal no puede atender

En el detalle, abrir **La sucursal no puede atender**, explicar el motivo y buscar otra sucursal. Se libera el origen y reserva un destino con todos los productos y capacidad. Si no existe alternativa, se cancela y libera, dejando la resolución registrada. No se vuelve a sucursales ya intentadas.

Las asignaciones no aceptadas vencen inicialmente a los 15 minutos por asignación, con un límite total de 45 minutos para pedidos verificados aún pendientes de aceptación. El supervisor actúa en el servidor. Desde central, **Revisar vencimientos** ejecuta una revisión manual del lote pendiente; iniciar preparación a tiempo acepta el pedido, no modifica su precio.

### Inventario

1. Entrar a Inventario y buscar el producto. La central puede elegir sucursal; una cuenta de sucursal consulta únicamente la suya.
2. Consultar físico, reservado y disponible (físico − reservado).
3. Para recepción, registrar **Entrada de mercadería**, unidades y motivo/referencia.
4. Para corrección, elegir **Ajuste por conteo físico** e introducir el saldo físico final, no la diferencia. Se comprueba el saldo que estaba viendo y que no sea menor a lo reservado.
5. Consultar el movimiento con saldo anterior, nuevo y motivo. Los registros no se editan; una corrección posterior se registra como otro ajuste.

Si una respuesta de movimiento se pierde, reintentar con los mismos datos en el formulario para conservar la misma clave de operación. Si se informa saldo desactualizado, actualizar antes de realizar un nuevo conteo.

### Incidencias y cancelación

Desde central, registrar categoría y descripción en el pedido. Iniciar revisión y, al resolver, indicar la solución. El registro general de una incidencia no cambia automáticamente la sucursal; usar la acción explícita de incapacidad de atención para reasignar. La cancelación requiere confirmación y libera las reservas previas a la salida.

![Incidencia resuelta en el panel](../06-evidencias/mvp-web-integrado-2026-11-12/operaciones-incidencia-resuelta.png)

*Figura 7. Evidencia histórica de atención de una incidencia.*

Para gestionar repartidores, el responsable técnico mantiene los registros del módulo de reparto; la central selecciona uno activo desde el panel. No se debe confundir la asignación de una entrega con la creación de una cuenta de acceso.

## Recuperación de errores

- Error de conexión: comprobar conexión/servidor y actualizar; no asumir éxito sin comprobar el estado.
- Sesión vencida: volver a iniciar sesión con tu cuenta personal.
- Falta de stock/capacidad: ajustar cantidades o productos; las líneas no se dividen entre sucursales.
- Código no encontrado: verificar que se pegó completo, sin reemplazarlo por el número del pedido.

- Verificación telefónica vencida: solicita una nueva llamada y sigue las indicaciones de la tienda.
- Permiso denegado: comprueba que tu cuenta corresponda a la sede o a central; no compartas credenciales.

## Alcance y privacidad

El sistema ofrece entrega a domicilio, no recojo en tienda ni cobro electrónico. No envía avisos automáticos, no calcula una ruta GPS en tiempo real ni mantiene historial de compras por cuenta de cliente. Conserva el código de seguimiento de manera privada y evita publicar capturas con datos personales.

Los datos de catálogo y existencia corresponden a esta propuesta. El servicio no tramita recetas ni recomienda equivalencias de medicamentos.
