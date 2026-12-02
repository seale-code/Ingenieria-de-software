# Clases Python del backend

Las 25 clases propias de [src/backend](../../src/backend) especializan excepciones. Heredan sus atributos y métodos, incluido args de BaseException. Los servicios de pedidos, inventario y reparto se implementan como funciones de módulo. Cada flecha apunta a la superclase directa.

```mermaid
classDiagram
    direction LR
    class comercio_DatosComercialesInvalidos["comercio.DatosComercialesInvalidos"]
    ValueError <|-- comercio_DatosComercialesInvalidos
    class comercio_ConfirmacionComercialReutilizada["comercio.ConfirmacionComercialReutilizada"]
    ValueError <|-- comercio_ConfirmacionComercialReutilizada
    class comercio_CotizacionActualizada["comercio.CotizacionActualizada"]
    ValueError <|-- comercio_CotizacionActualizada
    class entregas_s3_DatosEntregaInvalidos["entregas_s3.DatosEntregaInvalidos"]
    ValueError <|-- entregas_s3_DatosEntregaInvalidos
    class entregas_s3_PedidoNoEncontrado["entregas_s3.PedidoNoEncontrado"]
    LookupError <|-- entregas_s3_PedidoNoEncontrado
    class entregas_s3_RepartidorNoDisponible["entregas_s3.RepartidorNoDisponible"]
    LookupError <|-- entregas_s3_RepartidorNoDisponible
    class entregas_s3_EntregaDuplicada["entregas_s3.EntregaDuplicada"]
    ValueError <|-- entregas_s3_EntregaDuplicada
    class entregas_s3_EntregaNoEncontrada["entregas_s3.EntregaNoEncontrada"]
    LookupError <|-- entregas_s3_EntregaNoEncontrada
    class logistica_ErrorLogistica["logistica.ErrorLogistica"]
    soporte_pedidos_s3_ErrorSoportePedido <|-- logistica_ErrorLogistica
    class logistica_AsignacionResuelta["logistica.AsignacionResuelta"]
    logistica_ErrorLogistica <|-- logistica_AsignacionResuelta
    class pedidos_integracion_ConflictoConfirmacion["pedidos_integracion.ConflictoConfirmacion"]
    ValueError <|-- pedidos_integracion_ConflictoConfirmacion
    class pedidos_s2_DatosInvalidos["pedidos_s2.DatosInvalidos"]
    ValueError <|-- pedidos_s2_DatosInvalidos
    class pedidos_s2_ModuloNoInicializado["pedidos_s2.ModuloNoInicializado"]
    RuntimeError <|-- pedidos_s2_ModuloNoInicializado
    class preparacion_pedidos_ErrorPreparacionPedido["preparacion_pedidos.ErrorPreparacionPedido"]
    ValueError <|-- preparacion_pedidos_ErrorPreparacionPedido
    class preparacion_pedidos_PedidoNoEncontrado["preparacion_pedidos.PedidoNoEncontrado"]
    preparacion_pedidos_ErrorPreparacionPedido <|-- preparacion_pedidos_PedidoNoEncontrado
    class preparacion_pedidos_TransicionPreparacionInvalida["preparacion_pedidos.TransicionPreparacionInvalida"]
    preparacion_pedidos_ErrorPreparacionPedido <|-- preparacion_pedidos_TransicionPreparacionInvalida
    class repartidores_s3_DatosInvalidos["repartidores_s3.DatosInvalidos"]
    ValueError <|-- repartidores_s3_DatosInvalidos
    class repartidores_s3_RepartidorNoEncontrado["repartidores_s3.RepartidorNoEncontrado"]
    LookupError <|-- repartidores_s3_RepartidorNoEncontrado
    class soporte_pedidos_s3_ErrorSoportePedido["soporte_pedidos_s3.ErrorSoportePedido"]
    ValueError <|-- soporte_pedidos_s3_ErrorSoportePedido
    class soporte_pedidos_s3_PedidoNoEncontrado["soporte_pedidos_s3.PedidoNoEncontrado"]
    soporte_pedidos_s3_ErrorSoportePedido <|-- soporte_pedidos_s3_PedidoNoEncontrado
    class soporte_pedidos_s3_IncidenciaNoEncontrada["soporte_pedidos_s3.IncidenciaNoEncontrada"]
    soporte_pedidos_s3_ErrorSoportePedido <|-- soporte_pedidos_s3_IncidenciaNoEncontrada
    class soporte_pedidos_s3_PermisoDenegado["soporte_pedidos_s3.PermisoDenegado"]
    soporte_pedidos_s3_ErrorSoportePedido <|-- soporte_pedidos_s3_PermisoDenegado
    class soporte_pedidos_s3_TransicionPedidoInvalida["soporte_pedidos_s3.TransicionPedidoInvalida"]
    soporte_pedidos_s3_ErrorSoportePedido <|-- soporte_pedidos_s3_TransicionPedidoInvalida
    class soporte_pedidos_s3_TransicionIncidenciaInvalida["soporte_pedidos_s3.TransicionIncidenciaInvalida"]
    soporte_pedidos_s3_ErrorSoportePedido <|-- soporte_pedidos_s3_TransicionIncidenciaInvalida
    class soporte_pedidos_s3_DatosIncidenciaInvalidos["soporte_pedidos_s3.DatosIncidenciaInvalidos"]
    soporte_pedidos_s3_ErrorSoportePedido <|-- soporte_pedidos_s3_DatosIncidenciaInvalidos
```
