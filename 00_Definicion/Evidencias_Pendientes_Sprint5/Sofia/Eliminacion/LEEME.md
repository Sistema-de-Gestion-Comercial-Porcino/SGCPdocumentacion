# Evidencias de prueba en la web · Eliminación de registros (Sprint 5)

**Versión:** v5.3.2 · **Autor:** Dario Haziel Tambo Parra · **Fecha:** 15/12/2026

Capturas tomadas el 15/12/2026 en la web local (`http://127.0.0.1:5080`), con la API en `http://127.0.0.1:5081` y MySQL 8, usando la rama `sprint5/p1-correccion-documentos-comerciales` de la API (#42) y de la web (#37). La base empezó vacía y todos los datos se cargaron desde los formularios de la web, con las cuentas `prueba.*` de la sección 3.2 de `Reparto_del_SGCP/fuentes/Enunciado_Documentos_Comerciales_Sofia.md`.

| Archivo | Tarea · PR | Qué demuestra |
|---|---|---|
| `01_cliente_sin_pedidos_eliminado.png` | D-A · paso 1 | Con `prueba.propietario`, eliminar «Cliente Sin Pedidos» con motivo responde «Se eliminó definitivamente.» y el cliente desaparece de la lista. |
| `02_cliente_con_pedidos_a_la_papelera.png` | D-A · paso 2 | Eliminar «Chicharronería Doña Rosa», que tiene una cotización, un pedido cancelado y una seña: «Se movió a la papelera porque tiene: cotizaciones, pedidos, pagos.» |
| `03_bloqueo_producto_con_existencia.png` | D-A · paso 3 | Eliminar «Costilla de cerdo» con 5 kg en cámara se rechaza en la misma pantalla: «tiene 5 kg en existencia. Despáchalos o da de baja el stock antes de eliminarlo.» La web ya oculta «Eliminar lote» cuando el lote tiene existencia, por eso el bloqueo se muestra con el producto. |
| `04_papelera_con_el_cliente.png` | D-A · paso 4 | La papelera lista a Doña Rosa con la fecha en hora de Bolivia, quién la eliminó y el motivo. También está la entrada del lote LT-LOMO-01: eliminar una entrada de inventario primero la anula y después la conserva en la papelera. |
| `05_restaurar_pide_motivo.png` | D-A · paso 4 | «Restaurar» pide un motivo; sin él no se confirma. |
| `06_cliente_restaurado.png` | D-A · paso 4 | Con el motivo «La chicharronería reabrió»: «Se restauró. Quedó inactivo: actívalo desde su ficha para volver a usarlo.» |
| `07_ventas_sin_boton_eliminar.png` | D-A · paso 5 | Con `prueba.ventas` (sin `registros.eliminar`) la lista de clientes tiene «Ver», «Editar» y «Desactivar», pero no «Eliminar». Entrar a `/Papelera` por la dirección lleva a «Sin permiso» (comprobado en el mismo recorrido). |

## Cómo repetir las pruebas

1. Levantar el sistema como dice `00_Definicion/Como_ejecutar_el_sistema.md`, con la API y la web en la rama `sprint5/p1-correccion-documentos-comerciales`.
2. Crear con `admin` las cuentas `prueba.propietario` y `prueba.ventas`, y cargar desde la web un cliente sin pedidos, un cliente con pedidos y un producto con stock en cámara.
3. Seguir los cinco pasos de la sección 3.2 de `Reparto_del_SGCP/fuentes/Enunciado_Documentos_Comerciales_Sofia.md`.
4. Las pruebas automáticas están en `tests/SGCP.Verificacion/Eliminacion.cs` de la API.
