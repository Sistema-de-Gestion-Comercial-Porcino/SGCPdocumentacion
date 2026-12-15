# Documentos comerciales sin valor fiscal

El SGCP entrega al cliente una nota de venta al pedido entregado, un recibo por cada pago o seña y un estado de cuenta con los movimientos del cliente.

## Nota de venta

Se emite una vez por pedido entregado y se numera correlativamente (`NV-000001`, `NV-000002`). Los datos del cliente y las líneas se copian al emitir. Una nota con error se anula con motivo y no se reutiliza su número.

## Recibo

El recibo usa los datos existentes de `Pago` y sus aplicaciones. Las señas se identifican como recibo de seña y conservan información de devolución. Un pago anulado conserva el recibo con sello «ANULADO».

## Estado de cuenta

Lista cargos al debe, pagos y señas al haber y devoluciones al debe, con el saldo corrido y el periodo elegido.

Ninguno reemplaza una factura ni lleva datos fiscales como número de autorización, código de control o QR.
