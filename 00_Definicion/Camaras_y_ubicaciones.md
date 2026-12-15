# Cámaras y ubicaciones del almacén

**Versión:** v5.2.0 · **Sprint:** 5 · **Autor:** Angel Sebastian Eguez Mur · **Fecha:** 14/12/2026

Esta guía explica cómo el SGCP sabe **dónde** está cada producto del almacén. Hasta el Sprint 4 la ubicación era un texto libre («Cámara 1», «camara 1», «Cámara 1 · estante B»): dos personas podían escribir lo mismo de dos formas y el sistema no podía sumar ni bloquear por cámara. Desde la API v5.2.2 y la web v5.2.5 la ubicación sale de una lista de **cámaras**.

## 1. Qué es una cámara

Una cámara es un espacio físico del almacén donde se guardan lotes. Se administra en **Almacén → Cámaras** (permiso `inventario.administrar`; para verla alcanza `inventario.consultar`).

| Dato | Regla |
|---|---|
| Código | Único, hasta 20 caracteres (por ejemplo `CAM-001`). Repetido → `CAMARA_CODIGO_REPETIDO`. |
| Nombre | Hasta 80 caracteres (por ejemplo «Cámara 1»). |
| Tipo | `REFRIGERACION`, `CONGELACION` o `AMBIENTE`. |
| Capacidad (kg) | Mayor que cero (`CAMARA_CAPACIDAD_INVALIDA`). |
| Rango de temperatura | Obligatorio en refrigeración y congelación (`CAMARA_RANGO_REQUERIDO`); la mínima debe ser menor que la máxima (`CAMARA_RANGO_INVALIDO`). En ambiente no se guarda rango. |
| Activa | Una cámara inactiva sigue en la lista pero no recibe entradas (`CAMARA_INACTIVA`). |

Al dar **entrada física** a un pesaje se elige la cámara de la lista. El campo de texto que queda («Detalle», hasta 90 caracteres) sirve solo para el estante o el nivel; la ubicación guardada es «Nombre de la cámara · detalle».

## 2. Cómo se calcula la ocupación

- La ocupación es la suma de la **cantidad física** de las existencias de la cámara, pasada a kilogramos:
  - kg → igual;
  - g → dividido entre 1000;
  - unidad → 0, porque una pieza contada no tiene peso registrado (ver pesaje por unidad, API v5.2.0).
- **Libre = capacidad − ocupado.** La lista de cámaras muestra una barra con el porcentaje, y **Existencias** muestra una tarjeta por cámara arriba de la tabla.
- Si una entrada supera lo libre, la API responde `CAMARA_SIN_ESPACIO`. El mensaje dice cuántos kg quedan, y los `detalles` sugieren las cámaras activas con espacio suficiente; la web las muestra junto al campo.
- No se puede bajar la capacidad por debajo de lo ocupado (`CAMARA_CAPACIDAD_MENOR_A_OCUPADO`).
- No se puede desactivar ni eliminar una cámara con stock (`CAMARA_CON_STOCK`).
- Una cámara vacía que nunca se usó se elimina de forma definitiva. Si tiene historial, va a la papelera (`ServicioEliminacion`, igual que los demás registros).

## 3. Cómo se migraron los textos

La migración `Camaras` agrega la tabla `Camaras` y la columna `CamaraId` (nulable, con borrado restringido) en `Existencias` y `ControlesFrio`. Al arrancar, `DatosIniciales.CamarasDesdeUbicaciones` hace esto:

1. Toma los textos de ubicación que ya existían.
2. Los normaliza con `ClaveUbicacion`: sin tildes, en minúsculas y con un solo espacio, así «Cámara 1» y «camara  1» son la misma.
3. Por cada ubicación distinta crea una cámara `CAM-001`, `CAM-002`…, de refrigeración, 1000 kg y de 0 a 4 °C. Esos valores se corrigen después en la pantalla de Cámaras.
4. Enlaza cada existencia y cada control de frío con su cámara.

El proceso es idempotente: si se vuelve a ejecutar no duplica cámaras. En la base local de prueba, la «Cámara 1» de noviembre quedó como `CAM-001` con su stock.

## 4. Qué pasa con el control de frío

- El registro de frío de un **lote** o de una **cámara** elige la cámara de la lista (`CamaraId`). El de una **entrega** sigue usando un texto (el vehículo o el punto de entrega), porque no es una cámara del almacén.
- La lista de controles muestra la cámara y su rango. Si la temperatura medida sale del rango de la cámara, la fila dice **«Fuera del rango»**. La pantalla de registro avisa antes de guardar.
- Rechazar un control de una cámara bloquea **solo los lotes de esa cámara**. El bloqueo se filtra por `CamaraId` y ya no por coincidencia de texto, que podía alcanzar a otra cámara de nombre parecido.

## 5. Dónde está en el código

| Parte | Archivos |
|---|---|
| API | `Dominio/Entidades/Camara.cs`, `Servicios/ServicioCamaras.cs`, `Controllers/CamarasController.cs` (`api/v1/camaras`), `ServicioInventario` (entrada y frío), migraciones `*_Camaras` (MySQL y SQL Server) |
| Web | `Controllers/CamarasController.cs`, `Views/Camaras/*`, `Views/Almacen/Entrada.cshtml` y `Existencias.cshtml`, `Views/Frio/Registrar.cshtml` |
| Pruebas | `tests/SGCP.Verificacion/PendientesSebastian.cs` (alta, edición, estado, sin espacio, rechazo por cámara, ocupación y eliminación) |

PR: SGCPapi #31 (v5.2.2) y SGCPuiweb #28 (v5.2.5).
