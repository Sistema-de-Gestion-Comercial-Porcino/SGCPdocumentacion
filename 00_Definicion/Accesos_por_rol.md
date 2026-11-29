# Accesos por rol

Definidos con el equipo el 29 nov 2026, a partir del Superadministrador. Implementados en SGCPapi v5.1.8, SGCPuiweb v5.1.9 y SGCPuimovil v5.1.10. La API y la web aplican el mismo permiso: cada menú y cada botón de la web pide el permiso que exige la API.

G = ve y gestiona · V = solo ve · — = no lo ve. La columna CU es el caso de uso del diagrama.

| CU | Módulo | Superadmin | Propietario | Administrador | Finanzas | Ventas | Producción | Almacén | Repartidor | Comprador |
|---|---|---|---|---|---|---|---|---|---|---|
| CU01 | Acceso a la web | sí | sí | sí | sí | sí | sí | sí | sí | sí |
| CU02 | Cuentas de nivel superior | G | — | — | — | — | — | — | — | — |
| CU03 | Usuarios | G | G | G (niveles inferiores) | — | — | — | — | — | — |
| CU04 | Delegar rol de Finanzas | G | G | — | — | — | — | — | — | — |
| CU05 | Clientes | G | G | G | V | G | — | — | — | — |
| CU06 | Productos y clasificaciones | G | G | G | V | V | G | V | — | V |
| CU07 | Gestión de costos | G | G | V | G | V | — | — | — | — |
| CU08 | Cotizaciones | G | G | — | — | G | — | — | — | solicita y responde las suyas |
| CU09 | Pedidos | G | G | V | V | G | — | — | — | V (suyos) |
| CU10 | Sanidad, Producción e Incidencias | G | G | G | — | — | G | V | — | — |
| CU11 | Existencias | G | G | G | — | — | V | G | — | — |
| CU11 | Pesajes y entradas | G | G | G | — | — | — | G | — | — |
| CU11 | Pedidos por preparar | G | G | G | — | — | V | G | — | — |
| CU11 | Control de frío | G | G | G | — | — | — | G | G (sus entregas) | — |
| CU12 | Saldos, pagos, seguimiento y fiscal | G | G | — | G | G | — | — | — | — |
| CU13 | Entregas | G | G | G | — | G (retiro en el local) | — | — | G (las suyas) | — |
| CU13 | Rutas y transportes | G | G | G | — | — | — | — | — | — |
| CU13 | Conflictos de recepción | G | G | G | — | G | — | — | — | — |
| CU13 | App móvil | — | — | — | — | — | — | — | sí | — |
| CU14 | Reportes | todos | todos | clientes, pedidos, producción, inventario, entregas | pagos, pedidos | clientes, cotizaciones, pedidos, pagos, entregas | producción, inventario | producción, inventario | entregas | cotizaciones, pedidos, pagos, entregas (suyos) |
| CU15 | Auditoría | V | V | — | — | — | — | — | — | — |

## Qué hace cada rol

- **Superadministrador:** equipo de desarrollo. Ve y gestiona todo y crea las cuentas de nivel superior. No opera el negocio.
- **Propietario:** dueño de la chanchería. Fija costos y precios, ve márgenes, cobranza y auditoría, y delega el rol de Finanzas.
- **Administrador:** gestión operativa. Usuarios de menor nivel, clientes, catálogo, producción, inventario, frío, rutas, transportes y conflictos de entrega. Consulta costos sin editarlos. Sin cobranza, cotizaciones ni auditoría.
- **Finanzas:** costos, cargos, pagos, señas, seguimiento de cobro y registro fiscal.
- **Ventas:** mostrador. Clientes, cotizaciones y pedidos con el costo del día a la vista, cobro en el mostrador, registro fiscal y retiros en el local.
- **Producción:** desposte. Animales, sanidad, órdenes de producción, incidencias y el catálogo (productos y clasificaciones). Consulta los pedidos por preparar para planificar.
- **Almacén:** pesajes, entradas, lotes externos, reservas para los pedidos y control de frío de las cámaras.
- **Repartidor (Responsable de entrega):** sus entregas desde la app, la recepción con evidencia, el frío de la entrega y el cierre de su ruta. Es el único que entra a la app (permiso `entregas.repartir`).
- **Comprador:** su cliente. Catálogo con precios, solicitud y respuesta de cotizaciones, sus pedidos y sus reportes.

Solicitar cotización (comprador) y repartir (repartidor) dependen de quién es la persona, por eso ni el Superadministrador ni el Propietario las tienen.
