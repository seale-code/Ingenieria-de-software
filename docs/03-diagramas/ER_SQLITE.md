# Esquema físico de la tienda

Cada enlace corresponde a una clave foránea de SQLite. Las etiquetas identifican columnas de la tabla hija. Los índices parciales y las reglas por estado se explican en el [modelo](MODELO_DATOS.md).

```mermaid
erDiagram
    auditoria_operaciones {
        INTEGER id PK
        TEXT usuario
        TEXT ruta
        TEXT metodo
        TEXT accion
        INTEGER estado
        TEXT fecha
    }
    catalogo_comercial {
        INTEGER producto_id PK, FK
        TEXT marca
        INTEGER orden
        TEXT presentacion
        TEXT descripcion
        TEXT imagen
        INTEGER precio_centimos
        INTEGER precio_lista_centimos
        INTEGER maximo
        TEXT fuente
        TEXT fecha_fuente
    }
    productos ||..o| catalogo_comercial : "producto_id"
    categorias {
        INTEGER id PK
        TEXT codigo
        TEXT nombre
    }
    control_reservas {
        INTEGER pedido_id PK, FK
        INTEGER asignacion_id FK
        TEXT fecha_limite
        TEXT aceptada_en
    }
    historial_asignaciones ||..o| control_reservas : "asignacion_id"
    pedidos ||..o| control_reservas : "pedido_id"
    detalles_pedido {
        INTEGER id PK
        INTEGER pedido_id FK
        INTEGER producto_id FK
        INTEGER cantidad
    }
    productos ||..o{ detalles_pedido : "producto_id"
    pedidos ||..o{ detalles_pedido : "pedido_id"
    entregas {
        INTEGER id PK
        INTEGER pedido_id FK
        INTEGER repartidor_id FK
        TEXT estado
        TEXT fecha_asignacion
        TEXT fecha_salida
        TEXT fecha_entrega
        TEXT observaciones
    }
    repartidores ||..o{ entregas : "repartidor_id"
    pedidos ||..o| entregas : "pedido_id"
    historial_asignaciones {
        INTEGER id PK
        INTEGER pedido_id FK
        INTEGER sucursal_origen_id FK
        INTEGER sucursal_destino_id FK
        INTEGER asignacion_anterior_id FK
        TEXT causa
        TEXT observacion
        INTEGER incidencia_id FK
        TEXT solicitud_id
        TEXT actor_rol
        INTEGER actor_id
        TEXT fecha
    }
    incidencias_pedido |o..o{ historial_asignaciones : "incidencia_id"
    historial_asignaciones |o..o| historial_asignaciones : "asignacion_anterior_id"
    sucursales |o..o{ historial_asignaciones : "sucursal_destino_id"
    sucursales |o..o{ historial_asignaciones : "sucursal_origen_id"
    pedidos ||..o{ historial_asignaciones : "pedido_id"
    historial_estados {
        INTEGER id PK
        INTEGER pedido_id FK
        TEXT estado_anterior
        TEXT estado_nuevo
        TEXT fecha_cambio
        TEXT observacion
    }
    pedidos ||..o{ historial_estados : "pedido_id"
    incidencias_pedido {
        INTEGER id PK
        INTEGER pedido_id FK
        TEXT categoria
        TEXT descripcion
        TEXT reportado_por_rol
        INTEGER reportado_por_id
        TEXT estado
        TEXT resolucion
        TEXT atendido_por_rol
        INTEGER atendido_por_id
        TEXT fecha_creacion
        TEXT fecha_actualizacion
        TEXT fecha_resolucion
    }
    pedidos ||..o{ incidencias_pedido : "pedido_id"
    inventario {
        INTEGER producto_id PK, FK
        INTEGER sucursal_id PK, FK
        INTEGER cantidad
    }
    sucursales ||..o{ inventario : "sucursal_id"
    productos ||..o{ inventario : "producto_id"
    movimientos_inventario {
        INTEGER id PK
        INTEGER producto_id FK
        INTEGER sucursal_id FK
        TEXT tipo
        INTEGER cantidad_anterior
        INTEGER cantidad_nueva
        INTEGER variacion
        TEXT motivo
        TEXT solicitud_id
        INTEGER pedido_id FK
        INTEGER reserva_id FK
        TEXT actor_rol
        INTEGER actor_id
        TEXT fecha
    }
    inventario ||..o{ movimientos_inventario : "producto_id, sucursal_id"
    reservas_stock |o..o| movimientos_inventario : "reserva_id"
    pedidos |o..o{ movimientos_inventario : "pedido_id"
    operadores {
        TEXT usuario PK
        TEXT hash
        TEXT sucursal FK
        TEXT version
    }
    sucursales |o..o{ operadores : "sucursal"
    pedidos {
        INTEGER id PK
        TEXT codigo
        INTEGER sucursal_id FK
        TEXT estado
        TEXT fecha_creacion
    }
    sucursales ||..o{ pedidos : "sucursal_id"
    pedidos_comerciales {
        INTEGER pedido_id PK, FK
        TEXT cotizacion_id
        TEXT telefono
        TEXT direccion
        TEXT distrito
        INTEGER subtotal_centimos
        INTEGER envio_centimos
        INTEGER total_centimos
        TEXT moneda
        TEXT metodo_pago
    }
    pedidos ||..o| pedidos_comerciales : "pedido_id"
    plazos_compra {
        INTEGER pedido_id PK, FK
        TEXT limite
    }
    pedidos ||..o| plazos_compra : "pedido_id"
    politica_reservas {
        INTEGER id PK
        INTEGER plazo_minutos
    }
    precios_pedido {
        INTEGER pedido_id PK, FK
        INTEGER producto_id PK, FK
        INTEGER cantidad
        INTEGER precio_unitario_centimos
    }
    detalles_pedido ||..o| precios_pedido : "pedido_id, producto_id"
    productos {
        INTEGER id PK
        TEXT codigo
        TEXT nombre
        INTEGER categoria_id FK
    }
    categorias ||..o{ productos : "categoria_id"
    repartidores {
        INTEGER id PK
        TEXT codigo
        TEXT nombre
        INTEGER activo
    }
    reservas_stock {
        INTEGER id PK
        INTEGER pedido_id FK
        INTEGER producto_id FK
        INTEGER sucursal_id FK
        INTEGER cantidad
        TEXT estado
        TEXT fecha_creacion
        TEXT fecha_cierre
        TEXT fecha_vencimiento
    }
    inventario ||..o{ reservas_stock : "producto_id, sucursal_id"
    detalles_pedido ||..o{ reservas_stock : "pedido_id, producto_id"
    pedidos ||..o{ reservas_stock : "pedido_id"
    s2_capacidades {
        INTEGER sucursal_id PK, FK
        INTEGER capacidad_maxima
    }
    sucursales ||..o| s2_capacidades : "sucursal_id"
    s2_solicitudes {
        INTEGER pedido_id PK, FK
        TEXT cliente
        REAL latitud
        REAL longitud
        REAL distancia_km
    }
    pedidos ||..o| s2_solicitudes : "pedido_id"
    sucursales {
        INTEGER id PK
        TEXT codigo
        TEXT nombre
        REAL latitud
        REAL longitud
    }
    ventanas {
        TEXT llave PK
        INTEGER hasta
        INTEGER total
    }
    verificaciones {
        TEXT solicitud PK
        TEXT telefono
        INTEGER hasta
        TEXT digest
        INTEGER intentos
    }
```
