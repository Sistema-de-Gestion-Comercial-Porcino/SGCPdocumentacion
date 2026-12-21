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
| `s6-20-cliente-campos-opcionales.png` | Ficha del cliente: tipo desde el catálogo, correo nuevo y cada campo opcional marcado y explicado |
| `s6-21-ficha-invitar-portal.png` | Cliente recién creado, sin cuenta: botón «Invitar al portal» |
| `s6-22-codigo-invitacion.png` | Código de un solo uso (7 días) con el mensaje listo para WhatsApp |
| `s6-23-venta-mostrador.png` | Venta rápida (hoy «Venta directa») con «Se lo lleva ahora» y «Paga el total» |
| `s6-24-nota-al-contado.png` | Nota de venta emitida al instante: «Al contado · pagado al entregar» |
| `s6-25-nota-al-credito.png` | Nota de venta al crédito: a cuenta, saldo, vencimiento y «Reconozco adeudar…» con la firma |
| `s6-26-falta-stock.png` | Sin todo en cámara no se entrega en mostrador: el mensaje dice qué falta y no se registra nada |
| `s6-27-tipos-de-cliente.png` | Tipos de cliente editables con clientes, pedidos, ventas y participación de 12 meses |
| `s6-28-clientes-fidelizados.png` | «Clientes fidelizados» (antes «Clientes fieles»): antigüedad, pedidos, total comprado y descuento |
| `s6-29-activar-cuenta.png` | «¿Ya eres cliente? Termina tu registro»: teléfono, código, usuario y contraseña |
| `s6-30-portal-mis-pedidos.png` | El cliente activado ve en el portal su pedido de mostrador |
| `s6-31-login-rastrea-tu-pedido.png` | Inicio de sesión con el enlace «Rastrea tu pedido» |
| `s6-32-venta-directa-cliente-nuevo.png` | Venta directa a un cliente nuevo: se registra con nombre, teléfono y tipo en la misma venta |
| `s6-33-pedido-barra-de-estado.png` | Ficha del pedido: barra de estado «En preparación», código de seguimiento y «Enviar seguimiento por WhatsApp» |
| `s6-34-pedido-entregado-seguimiento.png` | Venta de mostrador del cliente nuevo: todos los pasos hechos, entregado |
| `s6-35-seguimiento-publico.png` | Página pública «Rastrea tu pedido», sin sesión y sin precios |
| `s6-36-seguimiento-celular.png` | La misma página en un celular: barra vertical y código de 16 caracteres |
| `s6-37-menu-administrador.png` | Menú en el orden del pedido (administrador): 1 Usuarios y clientes … 7 Cobro |
| `s6-38-menu-ventas.png` | El mismo menú para Ventas: solo sus secciones, numeradas de 1 a 5 |
| `s6-39-menu-almacen.png` | Menú de Almacén: catálogo, producción, almacén y preparación |
| `s6-40-menu-comprador.png` | Menú del comprador: Catálogo, Mis compras, Pagos y Consultas |
| `s6-41-menu-conserva-posicion.png` | Tras elegir «Recordatorios de cobro» al fondo del menú, el menú sigue donde estaba |
| `s6-42-avisar-cliente-preparada.png` | Entrega preparada: el mensaje trae «Avisar a Pensión La Casera por WhatsApp» |
| `s6-43-avisar-cliente-despachada.png` | Entrega despachada, con el mismo botón y el mensaje del nuevo paso |
| `s6-44-avisar-cliente-entregado.png` | Recepción conforme: el aviso dice que el pedido ya fue entregado |
| `s6-45-nota-venta-qr.png` | Nota de venta para imprimir con el QR «Sigue tu pedido» entre las firmas |
| `s6-46-nota-venta-pdf-qr.png` | La misma nota en PDF, con el QR y el código de seguimiento |
| `s6-47-antes-pedido-botones.png` | Antes (web v6.1.6, 1280 px): los botones del pedido en filas mezcladas con avisos |
| `s6-48-despues-pedido-acciones.png` | Después: «Qué hacer con este pedido» agrupa Cobro, Preparación y entrega, y Cambios al pedido, con un botón principal por grupo |
| `s6-49-tablero-1100px.png` | Tablero a 1100 px: los cinco indicadores en una fila, con el número alineado |
| `s6-50-producto-qr-administrador.png` | Ficha del producto (administrador): QR, stock y lotes, pedidos recientes |
| `s6-51-etiquetas-qr.png` | Hoja de etiquetas para imprimir (A4, 3 × 7) con QR, nombre, presentación y precio |
| `s6-52-producto-publico-celular.png` | Lo que ve el cliente al escanear el QR en el celular: precio, disponibilidad y «Pedir este producto» |
| `s6-53-trazabilidad-lote.png` | Trazabilidad del lote DEMO-L1: de dónde vino, dónde está y a qué pedidos, clientes y notas fue |
| `s6-54-buscador.png` | Buscador de la barra superior: productos y lotes que coinciden con «DEMO» |
| `s6-55-producto-vista-almacen.png` | La misma ficha vista por Almacén: stock y lotes, sin precio ni edición |
| `s6-56-producto-vista-ventas.png` | La misma ficha vista por Ventas: precio, costos y precios, pedidos recientes, sin lotes |
| `s6-57-pedido-lotes-por-linea.png` | Detalle del pedido: cada línea muestra el lote reservado y lleva a su trazabilidad |

Las capturas 15 a 19 son de la web v6.1.1 contra la API v6.1.7, con una base de prueba de 300 clientes y 1.200 pedidos. Las 20 a 30 son de la web v6.1.3 contra la API v6.1.9, con el escenario de demostración. Las 31 a 41, de la web v6.1.5 contra la API v6.1.11. Las 42 a 46, de la web v6.1.6 contra la API v6.1.12. La 47 es de la web v6.1.6 (antes de ordenar) y las 48 a 56, de la web v6.1.8 contra la API v6.1.13 (1440 × 900 a doble densidad; la 49 a 1100 px y la 52 en un iPhone 13).

Explicación de cada cambio: `../Observaciones_defensa_Sprint6.md`.
