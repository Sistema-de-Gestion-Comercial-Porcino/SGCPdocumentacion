# Evidencias de prueba en la web · Documentos comerciales (Sprint 5)

**Versión:** v5.3.2 · **Autor:** Dario Haziel Tambo Parra · **Fecha:** 16/12/2026

Capturas tomadas el 15 y el 16/12/2026 en la web local (`http://127.0.0.1:5080`), con la API en `http://127.0.0.1:5081` y MySQL 8, usando la rama `sprint5/p1-correccion-documentos-comerciales` de la API (#42) y de la web (#37). La base empezó vacía y todos los datos se cargaron desde los formularios de la web: catálogo, producción, almacén, cotizaciones, pedidos, entregas, pagos y señas. Las cuentas son las `prueba.*` del enunciado y el comprador `marcos.compras` (Marcos Gutiérrez), que se registró desde la página pública.

Datos de la prueba:

- **PED-001** de Marcos, al contado: 3 kg de chorizo a Bs 32 y 5 kg de costilla a Bs 36 (Bs 276). Seña de Bs 50, pago de Bs 100, un pago de Bs 10 anulado y un pago final de Bs 126. Retiro en el local, recepción conforme.
- **PED-002** del Restaurante El Chancho Feliz, a crédito: costilla, pierna y cabeza (Bs 677), servicio de despiece de Bs 20 y descuento de Bs 19 por la entrega observada. Pagos de Bs 300 y Bs 78 el 15/12, y de Bs 50 el 16/12.
- **PED-003** de la Chicharronería Doña Rosa: seña de Bs 40, devolución de Bs 15 y Bs 25 retenidos por acuerdo; pedido cancelado.

| Archivo | Tarea · PR | Qué demuestra |
|---|---|---|
| `01_nota_pedido_sin_entregar.png` | D-C · 4.4 paso 1 | Con `prueba.finanzas`, un pedido confirmado y sin entregar (PED-004) dice «La nota de venta se emite al entregar el pedido.» y no tiene botón. |
| `02_nota_pedido_entregado_boton_emitir.png` | D-C · 4.4 paso 2 | PED-001 entregado (preparado, despachado y con recepción conforme): aparece «Emitir nota de venta». |
| `03_nota_NV-000001_emitida.png` | D-B/D-C · 4.4 paso 3 | «Se emitió la nota de venta NV-000001.» El total (Bs 276) es la suma de los cargos del pedido, con el importe en letras, lo pagado, el saldo y las dos firmas. |
| `04_nota_NV-000001_pdf.png` | D-B · 4.4 paso 4 | El PDF: tamaño carta, blanco y negro, «Documento sin valor fiscal», cliente, fecha de entrega, importe en letras y las firmas. |
| `05_nota_anular_sin_motivo.png` | D-C · 4.4 paso 5 | Anular sin motivo: «Escribe el motivo de la anulación.» junto al campo, y la nota sigue vigente. |
| `06_nota_NV-000001_anulada.png` | D-B/D-C · 4.4 paso 5 | Con el motivo, la nota queda ANULADA y conserva su número y su motivo. |
| `07_nota_NV-000001_pdf_anulada.png` | D-B · 4.4 paso 5 | El PDF de la nota anulada lleva el sello ANULADA y el motivo. |
| `08_nota_NV-000002_reemitida.png` | D-B · 4.4 paso 5 | Se vuelve a emitir para PED-001: sale NV-000002. |
| `09_nota_NV-000003_servicio_y_descuento.png` | D-B · 4.3 | La nota de PED-002 copia los cargos vigentes: productos Bs 677, servicio Bs 20 y descuento acordado −Bs 19; total Bs 678. |
| `10_notas_listado.png` | D-C · 4.4 paso 6 | «Notas de venta» en Cobranza: solo las vigentes. |
| `11_notas_listado_con_anuladas.png` | D-C · 4.4 paso 6 | Con «Incluir anuladas» aparece NV-000001 como ANULADA. |
| `12_notas_filtro_por_cliente.png` | D-C · 4.4 paso 6 | Filtro por cliente elegido por su nombre (Marcos): NV-000001 y NV-000002, sin la del restaurante. |
| `13_nota_comprador_en_su_pedido.png` | D-C · 4.4 paso 7 | El comprador ve en su pedido la nota NV-000002 con «Ver» y «Descargar PDF», sin «Emitir». |
| `14_nota_comprador_sin_anular.png` | D-C · 4.4 paso 7 | El comprador abre su nota: no aparece la sección para anular. |
| `15_nota_comprador_otro_cliente_sin_permiso.png` | D-B · 4.4 paso 7 | El comprador entra por la dirección a la nota del restaurante: «Sin permiso». La franja amarilla, agregada a la captura, dice la sesión y la dirección abierta. |
| `16_nota_produccion_sin_permiso.png` | D-C · 4.4 paso 8 | `prueba.produccion` entra por la dirección a una nota: «Sin permiso». Tampoco tiene Pedidos en su menú, así que no ve el bloque de la nota. |
| `17_recibo_pago_cien.png` | D-E · 5.2 paso 1 | Recibo del pago REC-MARCOS-1: «Bs 100,00 (CIEN 00/100 BOLIVIANOS)», los dos cargos de PED-001 a los que se aplicó y el saldo actual del cliente. |
| `18_recibo_pago_cien_pdf.png` | D-D · 5.2 paso 2 | El PDF del mismo recibo. |
| `19_recibo_de_sena.png` | D-E · 5.2 paso 3 | Recibo de la seña SENA-MARCOS-1: «Anticipo del pedido PED-001». |
| `20_recibo_pago_anulado.png` | D-E · 5.2 paso 4 | El pago REC-MARCOS-ERR anulado: sello ANULADO y el motivo «Se cargó dos veces el mismo depósito». |
| `21_recibo_comprador_otro_cliente_sin_permiso.png` | D-D · 5.2 paso 5 | El comprador entra por la dirección al recibo del restaurante: «Sin permiso». |
| `22_estado_cobranza_del_cliente.png` | D-G · 6.2 paso 1 | Cobranza del restaurante: saldo total Bs 300,00. |
| `23_estado_de_cuenta_mismo_saldo.png` | D-F/D-G · 6.2 paso 1 | Su estado de cuenta: cargos con la nota NV-000003, servicio, descuento al haber, los dos pagos y «Saldo a la fecha Bs 300,00», igual que Cobranza (no tiene señas sin aplicar). |
| `24_estado_saldo_anterior.png` | D-F/D-G · 6.2 paso 2 | Al día siguiente (16/12) se registró el pago REC-REST-3 de Bs 50. Con «Desde» 16/12 aparece «Saldo anterior Bs 300,00», el pago al haber y «Saldo a la fecha Bs 250,00», el mismo saldo que muestra Cobranza; el pedido PED-002 sigue al día. |
| `25_estado_vista_de_impresion.png` | D-G · 6.2 paso 3 | Vista de impresión del navegador: sin menú, filtros ni botones. |
| `26_estado_pdf.png` | D-F · 6.2 paso 3 | El PDF del mismo filtro: «Saldo anterior 300,00», el pago de Bs 50, saldo Bs 250,00 en letras y el pedido con saldo pendiente. |
| `27_estado_mi_estado_de_cuenta.png` | D-G · 6.2 paso 4 | «Mi estado de cuenta» del comprador: solo su cliente, sin selector para elegir otro. |
| `28_estado_sena_devuelta_y_retenida.png` | D-F · 6.1 | Doña Rosa: la seña de Bs 40 al haber, la devolución de Bs 15 y los Bs 25 retenidos por acuerdo al debe; saldo Bs 0. Los cargos del pedido cancelado no aparecen porque quedaron anulados. |

## Cómo repetir las pruebas

1. Levantar el sistema como dice `00_Definicion/Como_ejecutar_el_sistema.md`, con la API y la web en la rama `sprint5/p1-correccion-documentos-comerciales`.
2. Con la base vacía, cargar desde la web el catálogo, un faeneo con sus lotes, las entradas a cámara y los pedidos de arriba, y llevar PED-001 y PED-002 hasta la recepción.
3. Seguir las secciones 4.4, 5.2 y 6.2 de `Reparto_del_SGCP/fuentes/Enunciado_Documentos_Comerciales_Sofia.md`.
4. Las pruebas automáticas están en `tests/SGCP.Verificacion/NotasVenta.cs` de la API y en `tests/SGCP.Web.Verificacion` de la web.
