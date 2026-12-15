# Evidencias de prueba en la web · Sebastián (Sprint 5)

**Versión:** v5.2.0 · **Autor:** Angel Sebastian Eguez Mur · **Fecha:** 14/12/2026

Capturas tomadas el 14/12/2026 en la web local (`http://localhost:5080`), con la API en `http://localhost:5081` y MySQL 8.4, usando las ramas de los PR de esta tarea. Cada archivo dice qué demuestra.

| Archivo | Tarea · PR | Qué demuestra |
|---|---|---|
| `01_pesar_lote_por_unidad.png` | S-A/S-B · API #32, web #29 | Con el lote LT-CABEZA-02 («Cabeza de cerdo», por unidad) se ocultan bruto, tara y neto y aparece «Cantidad (unidades)». |
| `02_pesar_cantidad_no_entera.png` | S-B · web #29 | Con 5,5 el navegador avisa junto al campo, con el mismo texto que la API (`PESAJE_CANTIDAD_INVALIDA`). |
| `03_pesajes_5_unidades.png` | S-A/S-B | El listado de Pesajes muestra «— · — · 5 unidades» para el lote por unidad y bruto, tara y neto en kg para los demás. |
| `04_orden_faeneo_solo_carne.png` | S-D · web #30 | En Planificar orden, el faeneo solo ofrece carne fresca (Costilla, Lomo). |
| `05_orden_cambio_de_tipo.png` | S-D | Al pasar a fabricación se vacía la fila de Costilla y aparece «Se quitaron de las previsiones… Costilla de cerdo». |
| `06_orden_error_con_producto.png` | S-C · API #33 | Se forzó Costilla en una fabricación saltando el filtro del navegador: la API responde `PREVISION_FAMILIA_INCOMPATIBLE` y el mensaje nombra «Costilla de cerdo». |
| `07_camaras_lista_ocupacion.png` | S-E/S-F · API #31, web #28 | Lista de cámaras con tipo, rango y barra de ocupación. |
| `08_camara_error_junto_al_campo.png` | S-F | Un código repetido o un rango inválido se muestra junto a su campo. |
| `09_entrada_sin_espacio_sugerencias.png` | S-E/S-F | Una entrada de 2000 kg en «Cámara 1» (987,5 kg libres) responde `CAMARA_SIN_ESPACIO` junto al campo; si ninguna otra cámara activa tiene espacio, el mensaje lo dice (si alguna lo tiene, la sugiere). |
| `10_existencias_por_camara.png` | S-F | Existencias con la columna Cámara, el filtro y una tarjeta de ocupación por cámara. |
| `11_frio_fuera_de_rango.png` | S-E/S-F | Un control a 7 °C en una cámara de 0 a 4 °C queda marcado «Fuera del rango». |
| `12_rechazo_bloquea_solo_su_camara.png` | S-E | Existencias filtradas por Cámara 3: tras rechazar su control de frío, el lote LT-120KG queda BLOQUEADO; la Cámara 1 sigue disponible. |
| `13_camara_con_stock_no_se_elimina.png` | S-E/S-F | Eliminar «Cámara 1» con 12,5 kg se rechaza (`CAMARA_CON_STOCK`) y el mensaje dice cuánto guarda. |
| `14_buscador_en_listas.png` | S-G · web #21 | El buscador de la lista de pesajes (Confirmar entrada) filtra al escribir «lomo» (`data-buscar`). |

## Cómo repetir las pruebas

1. Levantar el sistema como dice `00_Definicion/Como_ejecutar_el_sistema.md`, con la API en la rama `sprint5/p2-orden-produccion-api` y la web en `sprint5/p2-orden-produccion-web`.
2. Seguir el bloque «Probar en la web» de cada tarea en la sección 3 de `Reparto_del_SGCP/fuentes/Enunciado_Pendientes_SGCP.md`.
3. Las pruebas automáticas están en `tests/SGCP.Verificacion/PendientesSebastian.cs` (43 comprobaciones de la API) y en `tests/SGCP.Web.Verificacion` (46 de la web).
