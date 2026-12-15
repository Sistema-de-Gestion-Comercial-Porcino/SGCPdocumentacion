# Modelo de nota de venta

`NOTA_VENTA` tiene una cabecera por pedido emitido y `NOTA_VENTA_LINEA` contiene sus conceptos.

- `NOTA_VENTA.PedidoId` referencia al pedido.
- `NOTA_VENTA.ClienteId` referencia al cliente.
- `NOTA_VENTA.Numero` y `NOTA_VENTA.Codigo` identifican correlativamente el documento.
- `NOTA_VENTA.Lineas` contiene `NotaVentaLinea`.
- `NOTA_VENTA_LINEA.Orden`, `Cantidad`, `Unidad`, `Concepto`, `PrecioUnitario` y `Subtotal` reproducen la venta al momento de emitir.
