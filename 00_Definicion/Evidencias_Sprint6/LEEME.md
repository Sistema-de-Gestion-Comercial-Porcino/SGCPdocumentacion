# Evidencias del Sprint 6

Capturas del recorrido en el navegador del 17 de diciembre de 2026: web v6.1.0 contra la API v6.1.6 desplegada con Docker Compose, con el escenario de demostración cargado.

| Captura | Qué muestra |
|---|---|
| `s6-01-venta-rapida-vacia.png` | Pantalla de venta rápida: cliente, productos y pago en una sola pantalla |
| `s6-02-venta-rapida-llena.png` | Venta rápida llena para un cliente fiel |
| `s6-03-pedido-con-descuento.png` | Pedido confirmado y reservado en un paso, con el descuento por fidelidad aplicado solo |
| `s6-04-credito-sin-garantia.png` | Venta a crédito rechazada: falta la garantía del 30 % |
| `s6-05-venta-credito.png` | Venta a crédito registrada con un cheque de garantía |
| `s6-06-ajustar.png` | Ajustar un pedido confirmado (bajar cantidades con motivo) |
| `s6-07-deuda-vencida.png` | Crédito rechazado porque el cliente tiene un crédito vencido sin pagar |
| `s6-08-recordatorios.png` | Recordatorios de cobro con el enlace de WhatsApp |
| `s6-09-garantias.png` | Garantías del pedido |
| `s6-10-garantia-ejecutada.png` | Garantía ejecutada: su importe pasa a pago del pedido |
| `s6-11-por-producir.png` | Lo que falta producir, por producto y pedido |
| `s6-12-pedido-falta.png` | Ficha del pedido: reservado en cámara y lo que falta producir |
| `s6-13-entregar-lo-reservado.png` | «Entregar solo lo reservado» |
| `s6-14-fidelidad.png` | Clientes fieles y la regla del descuento |
| `s6-15-cobrar-desde-pedido.png` | «Cobrar» desde el pedido: el importe que se debe ya viene puesto; el comprobante es opcional |
| `s6-16-pago-registrado.png` | Pago registrado con su número de recibo `REC-…` puesto por el sistema (con doble clic se registró uno solo) |
| `s6-17-comprobante-repetido.png` | El mismo comprobante QR no se acepta en otro pago; el mensaje dice en qué recibo está |
| `s6-18-recibo-con-comprobante.png` | Recibo con el número del sistema y el comprobante del QR por separado |
| `s6-19-lote-automatico.png` | Lote recibido sin escribir código: el sistema le pone `LOT-…` |

Las capturas 15 a 19 son de la web v6.1.1 contra la API v6.1.7, con una base de prueba de 300 clientes y 1.200 pedidos.

Explicación de cada cambio: `../Observaciones_defensa_Sprint6.md`.
