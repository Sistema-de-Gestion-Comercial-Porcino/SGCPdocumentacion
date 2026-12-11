# Enunciado de pendientes del SGCP: revisión del 11 de diciembre de 2026

Sistema de Gestión Comercial Porcino (SGCP) · CRM de ventas para una chanchería de Santa Cruz de la Sierra

## 1. Para qué es este documento

Para: **Angel Sebastian Eguez Mur**, **Sofia Cuellar Roca** y **Victor Manuel Manrique Arancivia**. Fecha límite: **domingo 13 de diciembre de 2026 a las 23:59, hora de Bolivia**, con todo fusionado en `main`.

El 11 de diciembre se revisó el SGCP desde la web y quedaron seis pendientes. Este documento los reparte entre Sebastián, Sofía y Victor, con cada commit ya definido: qué archivo cambia, con qué mensaje y cómo se comprueba. Dario no tiene tareas en esta ronda: ya hizo la mayor parte de los commits del proyecto.

**Tabla 1**

*Los seis pendientes y quién los resuelve*

| N.º | Pendiente | Responsable | Sección |
|---|---|---|---|
| 1 | El pesaje de un lote por unidad pide peso bruto y tara (una cabeza de 5,5 − 0,5 quedó como «5 unidades») | Sebastián | 3.1 |
| 2 | No hay cámaras ni lugares de almacén administrados en un solo lugar; las listas largas no tienen buscador | Sebastián | 3.3 y 3.4 |
| 3 | Los errores no dicen dónde está el problema («producto sin familia», «no está activo», «unidad no compatible») | Victor | 5.2 |
| 4 | En una orden de faeneo aparecen insumos y el error no dice qué producto falla | Sebastián | 3.2 |
| 5 | No se puede eliminar casi nada, ni siquiera como superadministrador (se perdieron 10 puntos en Web III) | Sofía | 4 |
| 6 | No hay un tablero comercial que muestre cuánto se cobró y se vendió por día | Victor | 5.3 |

La meta es que, con estos commits, cada uno llegue a la misma cantidad de commits que Dario en el Excel de gestión (`02_Ingenieria_de_Software/Tareas_finales/Gestion_Sprints_SGCP.xlsx`, hoja «5 Control», regenerada el 11 de diciembre). Dario tiene 117 commits en `main` y el commit de este enunciado lo lleva a 118.

**Tabla 2**

*Commits en main y meta de cada integrante*

| Integrante | Commits hoy | Commits de este enunciado | Total al terminar |
|---|---|---|---|
| Angel Sebastian Eguez Mur | 18 | 100 | 118 |
| Sofia Cuellar Roca | 10 | 108 | 118 |
| Victor Manuel Manrique Arancivia | 17 | 101 | 118 |
| Dario Haziel Tambo Parra | 118 | 0 | 118 |

Los commits son pequeños a propósito, pero **cada uno es un cambio real que compila, pasa las pruebas y se puede mostrar**. Un commit que no cambia nada, o que junta dos filas de la tabla, no cumple este enunciado.

## 2. Reglas para los tres

### 2.1 Orden del trabajo por turnos

Para que no haya choques de código, el trabajo va en **siete turnos**. En cada turno los tres trabajan a la vez, pero cada uno en archivos que los otros dos no tocan en ese turno. Los PR de un turno se fusionan **en el orden de la tabla** y el turno siguiente empieza recién cuando están todos en `main`. Antes de abrir cada PR, y otra vez antes de fusionarlo, se hace `git pull origin main` en la rama.

**Tabla 3**

*Orden de trabajo por turnos*

| Turno | Victor | Sofía | Sebastián | Orden de fusión |
|---|---|---|---|---|
| 0 · viernes 11, noche | V-A: paquete vulnerable (1 commit) | — | — | V-A. Nadie fusiona nada antes |
| 1 · sábado 12, hasta las 12:00 | V-B: base de errores (API) | F-A: base de eliminación y su migración (API) | S-G: buscador en las listas (web) | V-B → F-A → S-G |
| 2 · sábado 12, de 12:00 a 18:00 | V-E: mensajes de cotizaciones, pedidos y finanzas (API) | F-B: base web de eliminación; F-C: eliminar datos maestros (API) | S-A y S-C: pesaje y orden de producción (API); S-B y S-D: lo mismo en la web | F-B → S-A → S-C → V-E → F-C → S-B → S-D |
| 3 · sábado 12, noche | V-C: errores en la web; V-D: mensajes de acceso, catálogo, clientes, usuarios y precios (API) | F-D: eliminar maestros (web); F-G: eliminar comerciales (API) | S-E: cámaras y su migración (API) | S-E → V-C → V-D → F-D → F-G |
| 4 · domingo 13, hasta las 13:00 | V-G: tablero (API); V-H: tablero (web) | F-H: eliminar comerciales (web); F-E: eliminar registros de operación (API) | S-F: cámaras (web) | S-F → F-H → V-G → V-H → F-E |
| 5 · domingo 13, de 13:00 a 19:00 | V-F: mensajes de entregas, inventario, producción y reportes (API) | F-F: eliminar operación (web); F-I y F-J: papelera | Revisa los PR de Sofía y Victor | F-F → V-F → F-I → F-J |
| 6 · domingo 13, hasta las 23:59 | V-I: documentación y evidencias | F-K: documentación y evidencias | S-H: documentación y evidencias | S-H → F-K → V-I; luego `comprobar.py --persona todos --compilar` |

Por qué este orden:

- **V-A va solo y primero**, porque mientras no esté en `main` ningún PR de la API pasa la CI (`--warnaserror` falla con NU1903).
- **Las migraciones nunca van a la vez:** la de Sofía (F-A) en el turno 1 y la de Sebastián (S-E) en el turno 3. Dos migraciones en paralelo chocan en `SgcpContextModelSnapshot.cs` y en `SgcpContextSqlServerModelSnapshot.cs`. Si igual ocurre, se borra la migración propia (`dotnet ef migrations remove`), se trae `main` y se vuelve a crear. Nunca se edita el snapshot a mano. Las cámaras además necesitan `IEliminable` de F-A.
- **Mensajes y eliminación no tocan los mismos servicios a la vez.** Victor cambia los mensajes de un grupo de servicios solo después de que Sofía agregó ahí sus métodos `Eliminar` (o antes de que empiece), nunca al mismo tiempo: comercial (V-E antes que F-G), maestros (F-C antes que V-D) y operación (S-E y F-E antes que V-F).
- **En la web pasa lo mismo:** el buscador (S-G) toca `site.js` y muchas vistas, así que va primero; los errores de la web (V-C) tocan `ClienteApiBase.cs` y `site.js`, así que van después de F-B y de S-G; las pantallas de Almacén y Frío las toca primero Sebastián (S-F) y después Sofía (F-F); y el menú (`_Layout.cshtml`), primero S-F y después F-J.
- **El commit de alertas del tablero** usa `FueraDeRango` de las cámaras, por eso V-G va en el turno 4, después de S-E.

Reglas de los turnos:

- Quien termina antes **no adelanta trabajo del turno siguiente**: revisa y prueba en la web los PR de los otros dos (2.3).
- Sofía y Sebastián tocan `ServicioProduccion.cs` en el turno 2 (ella agrega `Eliminar` de animal y de control sanitario; él cambia `Crear`, `Consumir` y `Confirmar`). Para que Git los junte sin conflicto, los métodos `Eliminar` se agregan **al final de la clase** y S-C se fusiona antes que F-C. Esa misma regla vale para todos los `Eliminar`.
- Cada PR agrega su fila al historial de versiones del `README.md`, y por eso el README casi siempre choca. Se resuelve conservando las dos filas, en orden de versión.
- Si un PR se atrasa, los que dependen de él esperan. Se avisa en el grupo con el PR y el motivo; no se reordena por cuenta propia.

### 2.2 Ramas, commits y versiones

- Una rama por PR, con el nombre de la tabla del PR (`sprint5/p2-…` Sebastián, `sprint5/p3-…` Sofía, `sprint5/p4-…` Victor), creada desde `main` actualizado.
- El mensaje de cada commit es **exactamente** el de la tabla, con el prefijo de versión del PR: `v5.2.0 - Sprint 5 - Pesaje: …`. Todos los commits de un PR llevan la misma versión. Es la convención de los README: MAYOR es el sprint (5) y MENOR es la parte de cada uno (2 Sebastián, 3 Sofía, 4 Victor).
- Se firma con el nombre de git de siempre, porque es el que reconoce el Excel (`99_Herramientas/integrador_20261129/datos_sprints.py`, línea 12): **sebaxtianmur89** (o «Candombe .»), **Sofia Cuellar Roca** y **VictorManrique01**. Con otro nombre, los commits no se cuentan. Comprobar con `git config user.name`.
- Ningún commit ni PR lleva líneas `Co-Authored-By`, «Generated with…» ni menciones a una IA.
- Cada commit compila y pasa los verificadores (2.6) **por sí solo**. Nada de «arreglo en el siguiente commit».
- La fila del historial de versiones del `README.md` del repositorio va dentro del último commit de cada PR, con el formato `| v5.2.0 | 2026-12-12 | 5 | Qué cambia | Tu nombre completo |`.

### 2.3 Pull requests

- Título: `<versión> - Sprint 5 - <título del PR>` (está en cada tabla).
- Descripción: qué cambia, la lista de commits, **la salida de los comandos de 2.6 pegada** y **las capturas de la web** de 2.7.
- Lo revisa **otro de los tres** (no el autor), que también levanta la web y repite la prueba. Eso además sube la revisión cruzada del Excel.
- Se fusiona con **«Create a merge commit»**. **Nunca «Squash and merge» ni «Rebase and merge»**: el squash junta todos los commits del PR en uno solo y el Excel cuenta uno. Si el repositorio no ofrece el merge commit, avisar antes de fusionar.
- Después de fusionar: borrar la rama y hacer `git checkout main && git pull`.

### 2.4 Contratos compartidos

Son las tres decisiones que usan los tres. Están tomadas: no se cambian sin hablarlo con el equipo.

**Errores con detalle (lo construye Victor en V-B; los demás ya lo usan en su código nuevo).** La respuesta de error sigue siendo `{codigo, mensaje, detalles}` (`Contratos/Respuestas/Respuestas.cs:3`). Cada elemento de `detalles` es `{campo, valor, motivo}`. El `mensaje` siempre dice **qué registro** (código o nombre), **qué está mal** y **qué hacer**. Ejemplo: `{"codigo":"CAMARA_SIN_ESPACIO","mensaje":"“Cámara 2” tiene 80 kg libres y la entrada es de 120 kg. Elige otra cámara o libera espacio.","detalles":[{"campo":"camaraId","valor":"CAM-002","motivo":"Sin espacio"}]}`. Si V-B todavía no está en `main`, se pasa igual un objeto anónimo con esas tres propiedades: la API ya lo acepta (`Comun/ReglaException.cs:3`).

**Eliminación (la construye Sofía en F-A; Sebastián la usa en las cámaras).** `DELETE api/v1/<recurso>/{id}?motivo=…` con el permiso `registros.eliminar` (solo SUPERADMIN y PROPIETARIO). Si el registro no tiene nada vinculado, se borra físicamente; si tiene historial, se marca como eliminado (`EliminadoEn`) y desaparece de los listados. Responde `{modo: "FISICO"|"LOGICO", vinculos: [...]}`. Todo queda en la auditoría con el motivo.

**El día es el de Bolivia.** La base guarda UTC. «Hoy», «del día» y los filtros por fecha se calculan en UTC−4 (Bolivia no tiene horario de verano). Un pago a las 23:30 del viernes es del viernes, aunque en UTC ya sea sábado.

### 2.5 Levantar el sistema y los usuarios de prueba

Se sigue `SGCPdocumentacion/00_Definicion/Como_ejecutar_el_sistema.md`: MySQL local, `dotnet user-secrets` y `dotnet run --project src/SGCP.Api` (puerto 5081, Swagger en `/swagger`), y en otra terminal `dotnet run --project src/SGCP.Web` (puerto 5080). La primera vez solo existe `admin`. Con `admin`, desde Usuarios, se crea una cuenta por perfil para probar los permisos: `prueba.propietario`, `prueba.administrador`, `prueba.ventas`, `prueba.finanzas`, `prueba.produccion`, `prueba.almacen` y `prueba.entrega`, con la clave que cada uno elija. Las claves no se suben al repositorio ni se pegan en los PR.

### 2.6 Comprobación con comandos (antes de cada commit)

```
cd SGCPapi
dotnet build SGCPapi.sln --configuration Release --warnaserror
dotnet run --project tests/SGCP.Verificacion --configuration Release -- --s234-sqlite
dotnet tool restore
dotnet ef migrations has-pending-model-changes --project src/SGCP.Api --context SgcpContext
dotnet ef migrations has-pending-model-changes --project src/SGCP.Api --context SgcpContextSqlServer

cd ../SGCPuiweb
dotnet build SGCPuiweb.sln --configuration Release --warnaserror
dotnet run --project tests/SGCP.Web.Verificacion --configuration Release
```

Lo esperado: la compilación termina con «0 Errores» (o «0 Error(s)»); el verificador de la API imprime líneas «OK …» y termina con «RESULTADO Clientes REST: … comprobaciones correctas», **sin ninguna línea «FALLÓ»**; las dos comprobaciones de migraciones dicen «No changes have been made to the model since the last migration.»; y el verificador web termina con «RESULTADO WEB: … comprobaciones de compatibilidad correctas». El 11 de diciembre, sobre `main`, el verificador de la API pasó 285 comprobaciones con SQLite y el de la web 46. El número solo puede subir.

Las pruebas nuevas van en un archivo por persona dentro de `tests/SGCP.Verificacion/` (`PendientesSebastian.cs`, `Eliminacion.cs` y `ErroresYTablero.cs`), con el mismo estilo de `ClientesRest.cs`: una clase estática con `Ejecutar(HttpClient http)` y una línea «OK …» por comprobación. Se llaman desde `Program.cs` justo después de `await SolicitudComprador.Ejecutar(http);` (línea 303), para que corran siempre, también sin MySQL. Cada módulo inicia sesión por su cuenta como `admin` con la clave de prueba `Prueba-local-2026!` (la fija `Program.cs:41` solo para la base temporal; así lo hace `SolicitudComprador.cs:35`), guarda el encabezado `Authorization` que encontró y lo deja igual al terminar, para no romper los módulos que corren después. La base de prueba ya trae el catálogo de ejemplo.

### 2.7 Probar en la web (obligatorio)

Que pasen los comandos **no alcanza**. Cada PR se prueba en la web, con la API y la web levantadas (2.5), siguiendo el bloque «Probar en la web» de su sección. Para cada prueba se guarda una captura de la pantalla con el resultado y se adjunta al PR. Un PR sin capturas no se aprueba. En cada prueba hay que mirar tres cosas:

1. El camino correcto funciona y el resultado se ve en la pantalla (no solo en Swagger).
2. El camino que debe fallar muestra el mensaje **junto al campo** y dice qué registro y qué hacer.
3. Un perfil sin permiso no ve el botón y, si entra por la dirección, llega a «Sin permiso».

### 2.8 Texto para la IA de cada uno

Si se trabaja con una IA, se le pega este texto (cambiando el nombre y la sección) antes de empezar:

```
Soy <nombre>. Trabajo en el SGCP (cuatro repositorios: SGCPapi, SGCPuiweb, SGCPuimovil, SGCPdocumentacion).
Lee completo SGCPdocumentacion/Reparto_del_SGCP/fuentes/Enunciado_Pendientes_SGCP.md.
Haz solo la sección <3, 4 o 5>, en el turno que indica la tabla de 2.1; nunca adelantes un PR de otro turno.
Dentro de cada PR, ve commit por commit en el orden de su tabla, después de git pull origin main.
Para cada commit: haz solo lo que dice su fila; corre los comandos de 2.6 y no sigas si algo falla;
haz el commit con el mensaje exacto de la tabla, con mi usuario de git, sin Co-Authored-By ni menciones a una IA.
Al terminar cada PR: levanta la API y la web, sigue «Probar en la web» de mi sección, guía las capturas
y corre: python3 SGCPdocumentacion/99_Herramientas/pendientes_sgcp/comprobar.py --persona <sebastian|sofia|victor>
Muéstrame la salida antes de abrir el PR. Si algo del documento no coincide con el código, no inventes:
detente y dime qué línea no coincide.
```

## 3. Sebastián: pesaje, orden de producción, cámaras y buscador

**Tabla 4**

*PR en el orden en que se abren*

| PR | Repositorio | Versión | Commits | Contenido |
|---|---|---|---|---|
| S-A | SGCPapi | v5.2.0 | 7 | Pesaje de lotes por unidad (API) |
| S-B | SGCPuiweb | v5.2.3 | 4 | Pesaje de lotes por unidad (web) |
| S-C | SGCPapi | v5.2.1 | 8 | Orden de producción: errores que nombran el producto (API) |
| S-D | SGCPuiweb | v5.2.4 | 5 | Orden de producción: productos según el tipo (web) |
| S-E | SGCPapi | v5.2.2 | 22 | Cámaras y lugares de almacén (API) |
| S-F | SGCPuiweb | v5.2.5 | 16 | Cámaras y lugares de almacén (web) |
| S-G | SGCPuiweb | v5.2.6 | 36 | Buscador en las listas largas (web) |
| S-H | SGCPdocumentacion | v5.2.0 | 2 | Cámaras y evidencias de prueba (documentación) |

### 3.1 Pesaje de un lote por unidad

**Qué pasa.** `ServicioInventario.Pesar` (línea 69) siempre calcula `Neto = PesoBruto − Tara` (línea 85), aunque el lote sea por `unidad`. En la revisión, una cabeza de cerdo pesada con bruto 5,5 y tara 0,5 quedó como «5 unidades disponibles». La unidad de cada producto es `kg`, `g` o `unidad` (`Contratos/Peticiones/Peticiones.cs:36`) y el lote la copia del producto.

**Qué se espera.** Si el lote es por unidad, la pantalla pide una **cantidad entera** y no pide bruto ni tara. Si es en kg o g, todo sigue igual. La API hace cumplir las dos reglas aunque alguien llame sin la web.

**Probar en la web** (perfil `prueba.almacen`):

1. Productos (con `admin`): crear «Cabeza de cerdo», unidad «Unidad». Almacén → Recibir lote externo de ese producto.
2. Almacén → Pesar: al elegir el lote, desaparecen bruto y tara y aparece «Cantidad». Escribir 5,5: el error sale junto al campo. Escribir 5 y guardar.
3. Confirmar la entrada: Existencias muestra **5 unidades**, no 5,000 kg. En Pesajes, bruto y tara muestran «—».
4. Repetir con un lote en kg (bruto 12,5 y tara 0,5): el neto es 12 kg, como antes.

### 3.2 Orden de producción: productos según el tipo

**Qué pasa.** La web carga todos los productos activos para cualquier orden (`Controllers/ProduccionController.cs:186`), así que en una orden de faeneo aparecen insumos y derivados. La API sí los rechaza, pero con un único mensaje para cinco causas distintas: «La previsión requiere producto activo, familia y unidad compatibles.» (`ServicioProduccion.cs:117`), sin decir cuál producto ni cuál causa.

**Qué se espera.** Faeneo muestra solo carne fresca y fabricación solo derivados. Cada error dice el producto y la causa.

**Probar en la web** (perfil `prueba.produccion`): Producción → Nueva orden. Con «Faeneo» la lista de productos solo trae carne fresca; al cambiar a «Fabricación» solo derivados, y la previsión que ya no corresponde se quita con un aviso. Con `admin`, desactivar «Costilla» y, en otra pestaña, enviar la orden que la usaba: el error dice «El producto “Costilla” está inactivo…» junto a esa fila.

### 3.3 Cámaras y lugares de almacén

**Qué pasa.** La ubicación es texto libre en dos lugares sin relación: `Existencia.Ubicacion` (la escribe la entrada física, `Views/Almacen/Entrada.cshtml:15`) y `ControlFrio.Ubicacion`. La lista de «cámaras» del formulario de frío se arma juntando esos textos (`Controllers/FrioController.cs:80`), así que «Cámara 1» y «camara 1 » cuentan como dos cámaras, y el bloqueo por falla de frío compara textos (`ServicioInventario.cs:323`). No se sabe cuánto espacio queda.

**Qué se espera.** Una pantalla para administrar cámaras con capacidad y rango de temperatura; la entrada física y el control de frío **eligen** una cámara de la lista; se ve la ocupación de cada una; y los textos que ya existen se convierten en cámaras sin perder historia. La capacidad se mide en kg; los lotes por unidad se muestran aparte.

**Probar en la web** (perfil `prueba.almacen`):

1. Almacén → Cámaras: aparecen las cámaras creadas a partir de los textos viejos. Crear «Cámara 3», 500 kg, 0 a 4 °C. Probar un código repetido y una mínima mayor que la máxima: cada error en su campo.
2. Dar entrada a un lote de 120 kg en una cámara con 80 kg libres: el error dice la cámara y los kg, y sugiere otras con espacio. Elegir una sugerida y guardar.
3. Existencias: columna «Cámara», filtro por cámara y la ocupación arriba. La barra de la cámara usada subió.
4. Frío → Registrar: elegir la cámara y poner 7 °C: aparece el aviso de fuera de rango. Rechazar con inicio de falla: solo se bloquean los lotes de esa cámara.
5. Intentar desactivar y eliminar una cámara con stock: se rechaza con los kg. Eliminar una vacía y nueva: borrado físico.

### 3.4 Buscador en las listas largas

**Qué pasa.** Las listas desplegables de lotes, productos, clientes, existencias o pedidos crecen sin límite y hay que recorrerlas a mano. Hay 32 listas que se llenan con datos del sistema.

**Qué se espera.** Un único componente, sin librerías externas, que se activa con `data-buscar` en el `<select>`. Así el formulario, el `asp-for`, la validación y lo que se envía al servidor siguen exactamente igual. Las listas cortas de valores fijos (unidad, tipo, estado) no lo llevan.

**Probar en la web:** en cada una de las 32 listas, escribir parte del nombre (con y sin tilde, con mayúsculas), elegir con el teclado (flechas y Enter), guardar el formulario y comprobar que se guardó lo elegido. En Nueva orden y en Cotización, agregar una fila nueva y comprobar que también tiene buscador. Probar en el celular (o con la ventana angosta) que el texto no se sale de la caja.

### 3.5 Commits de Sebastián

#### S-A · Pesaje de lotes por unidad (API)

Repositorio **SGCPapi** · rama `sprint5/p2-pesaje-unidad-api` · versión **v5.2.0** · título del PR: `v5.2.0 - Sprint 5 - Pesaje de lotes por unidad (API)`

**Tabla 5**

*Commits del PR S-A*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 1 | `v5.2.0 - Sprint 5 - Pesaje: el contrato acepta una cantidad para lotes por unidad` | `Contratos/Peticiones/ProduccionPeticiones.cs:25`: `PesajePeticion` pasa `PesoBruto` y `Tara` a `decimal?` y agrega `decimal? Cantidad`. |
| 2 | `v5.2.0 - Sprint 5 - Pesaje: un lote por unidad exige una cantidad entera` | `Servicios/ServicioInventario.cs`, método `Pesar` (línea 69): si `lote.Unidad == "unidad"`, `Cantidad` es obligatoria, entera y mayor que cero. Si no, `PESAJE_CANTIDAD_INVALIDA` (400) con detalle en el campo `Cantidad`. |
| 3 | `v5.2.0 - Sprint 5 - Pesaje: un lote por unidad no admite peso bruto ni tara` | Mismo método: si el lote es por unidad y llegan `PesoBruto` o `Tara`, responde `PESAJE_UNIDAD_SIN_PESO` (400) y dice el código y el producto del lote. |
| 4 | `v5.2.0 - Sprint 5 - Pesaje: un lote en kg o g sigue exigiendo bruto y tara` | Para `kg` y `g` se mantiene la regla actual de bruto y tara (línea 72), pero el mensaje dice el lote, y se rechaza `Cantidad` con `PESAJE_CANTIDAD_NO_CORRESPONDE`. |
| 5 | `v5.2.0 - Sprint 5 - Pesaje: por unidad se guarda neto igual a la cantidad y tara cero` | Al crear el `Pesaje` (línea 79) para un lote por unidad: `PesoBruto = Neto = Cantidad`, `Tara = 0`. La entrada física (línea 115) suma ese neto sin cambios. |
| 6 | `v5.2.0 - Sprint 5 - Verificador: pesaje de un lote por unidad` | Archivo nuevo `tests/SGCP.Verificacion/PendientesSebastian.cs`, llamado desde `Program.cs` después de `SolicitudComprador.Ejecutar` (línea 303). Lote externo de «Cabeza de cerdo» por unidad: 5 da 5 disponibles al dar entrada; 5,5 responde `PESAJE_CANTIDAD_INVALIDA`; bruto y tara responden `PESAJE_UNIDAD_SIN_PESO`. |
| 7 | `v5.2.0 - Sprint 5 - Verificador: el pesaje en kg no cambia` | En el mismo archivo: bruto 12,5 y tara 0,5 dan neto 12; enviar `Cantidad` en un lote en kg responde `PESAJE_CANTIDAD_NO_CORRESPONDE`. Incluye la fila v5.2.0 del historial en `README.md`. |

#### S-B · Pesaje de lotes por unidad (web)

Repositorio **SGCPuiweb** · rama `sprint5/p2-pesaje-unidad-web` · versión **v5.2.3** · título del PR: `v5.2.3 - Sprint 5 - Pesaje de lotes por unidad (web)`

**Tabla 6**

*Commits del PR S-B*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 8 | `v5.2.3 - Sprint 5 - Pesar: el formulario cambia según la unidad del lote` | `Views/Almacen/Pesar.cshtml`: cada opción ya trae `data-unidad` (línea 15). Si el lote es por unidad, se ocultan bruto y tara y aparece «Cantidad (unidades)» con `step=1` y `min=1`. |
| 9 | `v5.2.3 - Sprint 5 - Pesar: el controlador envía la cantidad a la API` | `Controllers/AlmacenController.cs` y su ViewModel: agrega `Cantidad`; envía `Cantidad` o `PesoBruto`/`Tara` según la unidad, nunca los tres. |
| 10 | `v5.2.3 - Sprint 5 - Pesajes: el listado muestra unidades enteras para lotes por unidad` | `Views/Almacen/Pesajes.cshtml`: «5 unidades» en neto, y «—» en bruto y tara. |
| 11 | `v5.2.3 - Sprint 5 - Pesar: el navegador avisa si la cantidad no es entera` | Validación del lado del navegador junto al campo, con el mismo texto que la API. Incluye la fila v5.2.3 en `README.md`. |

#### S-C · Orden de producción: errores que nombran el producto (API)

Repositorio **SGCPapi** · rama `sprint5/p2-orden-produccion-api` · versión **v5.2.1** · título del PR: `v5.2.1 - Sprint 5 - Orden de producción: errores que nombran el producto (API)`

**Tabla 7**

*Commits del PR S-C*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 12 | `v5.2.1 - Sprint 5 - Orden de producción: dice qué producto no existe` | `Servicios/ServicioProduccion.cs:113-117`: se separa la condición única de `PREVISION_INVALIDA`. Primero `PRODUCTO_NO_ENCONTRADO` (404) con detalle `Previsiones[i].ProductoId`. |
| 13 | `v5.2.1 - Sprint 5 - Orden de producción: dice qué producto está inactivo` | `PREVISION_PRODUCTO_INACTIVO`: «El producto «Costilla» está inactivo: actívalo en Productos o quítalo de la orden.» |
| 14 | `v5.2.1 - Sprint 5 - Orden de producción: dice qué clasificación está inactiva` | `PREVISION_CLASIFICACION_INACTIVA`, con el nombre del producto y el de su clasificación. |
| 15 | `v5.2.1 - Sprint 5 - Orden de producción: dice la unidad esperada y la recibida` | `PREVISION_UNIDAD_INCOMPATIBLE`: «“Costilla” se vende en kg y la previsión dice unidad.» |
| 16 | `v5.2.1 - Sprint 5 - Orden de producción: explica qué familia admite cada tipo` | `PREVISION_FAMILIA_INCOMPATIBLE`: «Una orden de faeneo solo prevé carne fresca; “Manteca” es un derivado.» (fabricación → derivado). |
| 17 | `v5.2.1 - Sprint 5 - Resultados de producción: los mismos mensajes con nombre` | `Patrones/Produccion/FabricaResultado.cs` (método `Para`, línea 63) y `ServicioProduccion.Confirmar` (línea 169): cada rechazo dice el producto y el motivo. |
| 18 | `v5.2.1 - Sprint 5 - Consumo de insumos: el error dice el lote y lo disponible` | `ServicioProduccion.Consumir` (línea 143): «El lote LOT-… de “Manteca” tiene 3 kg; pediste 5 kg.» |
| 19 | `v5.2.1 - Sprint 5 - Verificador: cada error de la orden dice su producto` | En `PendientesSebastian.cs`: un caso por código nuevo, comprobando `codigo` y que el `mensaje` contiene el nombre del producto. Incluye la fila v5.2.1 en `README.md`. |

#### S-D · Orden de producción: productos según el tipo (web)

Repositorio **SGCPuiweb** · rama `sprint5/p2-orden-produccion-web` · versión **v5.2.4** · título del PR: `v5.2.4 - Sprint 5 - Orden de producción: productos según el tipo (web)`

**Tabla 8**

*Commits del PR S-D*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 20 | `v5.2.4 - Sprint 5 - Nueva orden: cada producto indica su familia` | `Views/Produccion/Nueva.cshtml:26`: cada opción lleva `data-familia` (CARNE_FRESCA, DERIVADO o INSUMO). Si `ProductoDto` no trae la familia, agregarla en `Models/Dtos`. |
| 21 | `v5.2.4 - Sprint 5 - Nueva orden: faeneo muestra solo carne fresca y fabricación solo derivados` | Script de la vista, a partir de `#tipo-orden` (línea 13). Los insumos nunca aparecen como previsión. |
| 22 | `v5.2.4 - Sprint 5 - Nueva orden: cambiar el tipo limpia las previsiones que ya no corresponden` | Las filas que ya no aplican se vacían y aparece un aviso que dice cuáles se quitaron. |
| 23 | `v5.2.4 - Sprint 5 - Nueva orden: aviso si no hay productos para el tipo elegido` | «No hay productos de carne fresca activos. Créalos en Productos.», con enlace. |
| 24 | `v5.2.4 - Sprint 5 - Confirmar resultados: solo productos de la familia de la orden` | `Views/Produccion/Confirmar.cshtml` con el mismo filtro. Incluye la fila v5.2.4 en `README.md`. |

#### S-E · Cámaras y lugares de almacén (API)

Repositorio **SGCPapi** · rama `sprint5/p2-camaras-api` · versión **v5.2.2** · título del PR: `v5.2.2 - Sprint 5 - Cámaras y lugares de almacén (API)`

**Tabla 9**

*Commits del PR S-E*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 25 | `v5.2.2 - Sprint 5 - Cámara: entidad y configuración` | `Dominio/Entidades/Camara.cs`: `Id`, `Codigo` (único, 20), `Nombre` (80), `Tipo` (enum nuevo `TipoCamara`: REFRIGERACION, CONGELACION, AMBIENTE), `CapacidadKg` (> 0), `TemperaturaMinima` y `TemperaturaMaxima` (nulas en AMBIENTE) y `Activa`. Implementa `IEliminable` (sección 4). `Datos/Configuraciones/CamaraConfiguration.cs` y `DbSet<Camara> Camaras` en `SgcpContext`. |
| 26 | `v5.2.2 - Sprint 5 - Cámara: existencias y controles de frío apuntan a una cámara` | `Existencia.CamaraId` y `ControlFrio.CamaraId` (`Guid?`, `DeleteBehavior.Restrict`). El texto `Ubicacion` se conserva para el historial. |
| 27 | `v5.2.2 - Sprint 5 - Migración MySQL de cámaras` | `dotnet ef migrations add Camaras --project src/SGCP.Api --context SgcpContext --output-dir Datos/Migraciones`. |
| 28 | `v5.2.2 - Sprint 5 - Migración SQL Server de cámaras` | Lo mismo con `--context SgcpContextSqlServer --output-dir Datos/MigracionesSqlServer`. |
| 29 | `v5.2.2 - Sprint 5 - Arranque: las ubicaciones escritas a mano pasan a ser cámaras` | `Datos/DatosIniciales.cs`: por cada texto distinto de `Existencias.Ubicacion` sin cámara crea `CAM-001`, `CAM-002`… (REFRIGERACION, 1000 kg, 0 a 4 °C, nombre = el texto) y enlaza las existencias y los controles de frío con ese texto. Debe ser idempotente: arrancar dos veces no duplica. |
| 30 | `v5.2.2 - Sprint 5 - Cámaras: alta con validaciones que dicen el campo` | `Servicios/ServicioCamaras.cs`: código repetido, capacidad menor o igual a cero y mínima mayor o igual a máxima, cada una con su detalle de campo. |
| 31 | `v5.2.2 - Sprint 5 - Cámaras: edición sin bajar la capacidad por debajo de lo ocupado` | `CAMARA_CAPACIDAD_MENOR_A_OCUPADO`: «“Cámara 1” tiene 1.150 kg; la capacidad no puede ser 1.000 kg.» |
| 32 | `v5.2.2 - Sprint 5 - Cámaras: activar y desactivar` | No se desactiva una cámara con stock: `CAMARA_CON_STOCK`, con los kg y la cantidad de lotes. |
| 33 | `v5.2.2 - Sprint 5 - Cámaras: eliminar con la regla común de eliminación` | Borrado físico si nunca tuvo existencias ni controles; borrado lógico si tiene historial; error si tiene stock. Usa `ServicioEliminacion` (sección 4). |
| 34 | `v5.2.2 - Sprint 5 - Cámaras: cálculo de ocupación` | Kg ocupados (los gramos se dividen entre 1000), unidades contadas aparte, porcentaje de la capacidad y lotes que contiene. |
| 35 | `v5.2.2 - Sprint 5 - Cámaras: listado con búsqueda y paginación` | Búsqueda por código o nombre, sin distinguir mayúsculas ni tildes, con el `ResultadoPaginado` de siempre. |
| 36 | `v5.2.2 - Sprint 5 - Cámaras: endpoints` | `Controllers/CamarasController.cs`, ruta `api/v1/camaras`: GET (`?activa`, `?busqueda`), GET `{id}`, GET `{id}/ocupacion`, POST, PUT `{id}`, POST `{id}/estado` y DELETE `{id}?motivo=`. Lectura con `inventario.consultar`, escritura con `inventario.administrar` y DELETE con `registros.eliminar`. |
| 37 | `v5.2.2 - Sprint 5 - Entrada de inventario: se elige la cámara` | `EntradaPeticion` (línea 27) pasa a `(Guid PesajeId, Guid CamaraId, string? Ubicacion)`; `Ubicacion` queda como detalle opcional (estante o nivel). `ServicioInventario.Entrada` (línea 102) guarda `CamaraId`. |
| 38 | `v5.2.2 - Sprint 5 - Entrada de inventario: la cámara debe estar activa y tener espacio` | `CAMARA_INACTIVA` y `CAMARA_SIN_ESPACIO`: «“Cámara 2” tiene 80 kg libres y la entrada es de 120 kg.» Los lotes por unidad no ocupan kg. |
| 39 | `v5.2.2 - Sprint 5 - Control de frío: la cámara se elige de la lista` | `FrioPeticion` agrega `Guid? CamaraId`. `BloquearCamara` (línea 321) filtra por `CamaraId` cuando viene y conserva el filtro por texto para los registros antiguos. |
| 40 | `v5.2.2 - Sprint 5 - Control de frío: la consulta marca las lecturas fuera de rango` | Campo `FueraDeRango` según el rango de la cámara. Lo usa el tablero de Victor. |
| 41 | `v5.2.2 - Sprint 5 - Existencias: devuelven la cámara y se pueden filtrar por ella` | GET `existencias?camaraId=`; el DTO agrega `CamaraId` y `CamaraNombre`. |
| 42 | `v5.2.2 - Sprint 5 - Auditoría de cámaras` | `CREAR_CAMARA`, `EDITAR_CAMARA`, `ESTADO_CAMARA` y `ELIMINAR_*`, con el módulo «Camara» en `auditoria/modulos`. |
| 43 | `v5.2.2 - Sprint 5 - Verificador: alta, edición y estado de cámaras` | En `PendientesSebastian.cs`. |
| 44 | `v5.2.2 - Sprint 5 - Verificador: entrada sin espacio y cámara inactiva` | Cada caso comprueba el código y que el mensaje tiene el nombre de la cámara y los kg. |
| 45 | `v5.2.2 - Sprint 5 - Verificador: el rechazo de una cámara bloquea solo sus lotes` | Dos cámaras con un lote cada una: rechazar la 1 bloquea su lote y deja apto el de la 2. |
| 46 | `v5.2.2 - Sprint 5 - Verificador: ocupación con lotes en kg, en g y por unidad, y eliminación` | 500 g suman 0,5 kg; las unidades no suman kg. Eliminar una cámara vacía es físico y una con historial es lógico. Incluye la fila v5.2.2 en `README.md`. |

#### S-F · Cámaras y lugares de almacén (web)

Repositorio **SGCPuiweb** · rama `sprint5/p2-camaras-web` · versión **v5.2.5** · título del PR: `v5.2.5 - Sprint 5 - Cámaras y lugares de almacén (web)`

**Tabla 10**

*Commits del PR S-F*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 47 | `v5.2.5 - Sprint 5 - Cámaras: cliente de la API y DTO` | `Services/CamarasApi.cs` (hereda de `ClienteApiBase`), registrado en `Program.cs`; `CamaraDto` en `Models/Dtos`. |
| 48 | `v5.2.5 - Sprint 5 - Cámaras: entrada en el menú de Almacén` | `Views/Shared/_Layout.cshtml`, visible con `inventario.consultar`. |
| 49 | `v5.2.5 - Sprint 5 - Cámaras: listado con barra de ocupación` | `Views/Camaras/Index.cshtml`: código, nombre, tipo, rango, capacidad, barra de ocupación en porcentaje y estado. |
| 50 | `v5.2.5 - Sprint 5 - Cámaras: aviso cuando todavía no hay cámaras` | Listado vacío con el texto «Todavía no hay cámaras» y un botón para crear la primera. |
| 51 | `v5.2.5 - Sprint 5 - Cámaras: búsqueda en el listado` | Caja de búsqueda por código o nombre, con la paginación de `_Paginacion`. |
| 52 | `v5.2.5 - Sprint 5 - Cámaras: formulario de alta` | `Views/Camaras/Formulario.cshtml`; los errores de la API aparecen junto al campo. |
| 53 | `v5.2.5 - Sprint 5 - Cámaras: edición` | El mismo formulario; si la capacidad baja de lo ocupado, el error aparece en el campo de capacidad. |
| 54 | `v5.2.5 - Sprint 5 - Cámaras: activar y desactivar con confirmación` | Usa `Views/Shared/Confirmacion.cshtml`. |
| 55 | `v5.2.5 - Sprint 5 - Cámaras: eliminar con confirmación y motivo` | Usa la confirmación de eliminación de la sección 4. |
| 56 | `v5.2.5 - Sprint 5 - Cámaras: detalle con los lotes que contiene` | `Views/Camaras/Detalle.cshtml`. |
| 57 | `v5.2.5 - Sprint 5 - Entrada: se elige una cámara de la lista, con su espacio libre` | `Views/Almacen/Entrada.cshtml:15`: el texto libre se reemplaza por una lista «Cámara 1 · 450 kg libres» más un campo opcional «Estante o nivel». |
| 58 | `v5.2.5 - Sprint 5 - Entrada: si no hay espacio, se sugieren cámaras con lugar` | El error aparece junto al campo de la cámara y debajo se listan las cámaras activas con espacio suficiente. |
| 59 | `v5.2.5 - Sprint 5 - Frío: la lista de cámaras sale de la API de cámaras` | `Controllers/FrioController.cs:80` deja de armar la lista a partir del texto de las existencias. |
| 60 | `v5.2.5 - Sprint 5 - Frío: al elegir una cámara se ve su rango y se avisa si la lectura queda fuera` | Aviso en la pantalla antes de guardar; la evaluación la sigue decidiendo la persona. |
| 61 | `v5.2.5 - Sprint 5 - Existencias: columna y filtro por cámara` | `Views/Almacen/Existencias.cshtml`. |
| 62 | `v5.2.5 - Sprint 5 - Existencias: ocupación de cada cámara arriba de la tabla` | Una tarjeta pequeña por cámara activa. Incluye la fila v5.2.5 en `README.md`. |

#### S-G · Buscador en las listas largas (web)

Repositorio **SGCPuiweb** · rama `sprint5/p2-buscador-listas` · versión **v5.2.6** · título del PR: `v5.2.6 - Sprint 5 - Buscador en las listas largas (web)`

**Tabla 11**

*Commits del PR S-G*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 63 | `v5.2.6 - Sprint 5 - Buscador para listas largas` | `wwwroot/js/site.js`: función que mejora todo `select[data-buscar]`: pone una caja de texto, filtra mientras se escribe sin distinguir mayúsculas ni tildes, y mantiene el `select` original oculto, así el formulario, el `asp-for` y la validación no cambian. |
| 64 | `v5.2.6 - Sprint 5 - Buscador: teclado y lectores de pantalla` | Flechas, Enter y Esc; `role="combobox"`, `aria-expanded`, `aria-controls` y `aria-activedescendant`; «Sin resultados» cuando no hay coincidencias. |
| 65 | `v5.2.6 - Sprint 5 - Buscador: estilos con los colores de la web` | `wwwroot/css/site.css`, con las variables de `:root`. |
| 66 | `v5.2.6 - Sprint 5 - Buscador: también en filas que se agregan después` | Previsiones de producción y detalles de cotización agregan filas con JavaScript; el buscador se inicializa en cada fila nueva. |
| 67 | `v5.2.6 - Sprint 5 - Buscador en Almacen: lote` | `Views/Almacen/Pesar.cshtml`: `data-buscar` en la lista «Lote». Comprobar en la web que se puede escribir, elegir y guardar. |
| 68 | `v5.2.6 - Sprint 5 - Buscador en Almacen: pesaje` | `Views/Almacen/Entrada.cshtml`: `data-buscar` en la lista «Pesaje». Comprobar en la web que se puede escribir, elegir y guardar. |
| 69 | `v5.2.6 - Sprint 5 - Buscador en Almacen: cámara` | `Views/Almacen/Entrada.cshtml`: `data-buscar` en la lista «Cámara». Comprobar en la web que se puede escribir, elegir y guardar. |
| 70 | `v5.2.6 - Sprint 5 - Buscador en Almacen: producto` | `Views/Almacen/RecibirLote.cshtml`: `data-buscar` en la lista «Producto». Comprobar en la web que se puede escribir, elegir y guardar. |
| 71 | `v5.2.6 - Sprint 5 - Buscador en Almacen: existencia` | `Views/Almacen/Reservar.cshtml`: `data-buscar` en la lista «Existencia». Comprobar en la web que se puede escribir, elegir y guardar. |
| 72 | `v5.2.6 - Sprint 5 - Buscador en Almacen: filtro de producto` | `Views/Almacen/Existencias.cshtml`: `data-buscar` en la lista «Filtro de producto». Comprobar en la web que se puede escribir, elegir y guardar. |
| 73 | `v5.2.6 - Sprint 5 - Buscador en Cobranza: cliente` | `Views/Cobranza/Index.cshtml`: `data-buscar` en la lista «Cliente». Comprobar en la web que se puede escribir, elegir y guardar. |
| 74 | `v5.2.6 - Sprint 5 - Buscador en Cobranza: cargo` | `Views/Cobranza/Senas.cshtml`: `data-buscar` en la lista «Cargo». Comprobar en la web que se puede escribir, elegir y guardar. |
| 75 | `v5.2.6 - Sprint 5 - Buscador en Cotizaciones: cliente` | `Views/Cotizaciones/Formulario.cshtml`: `data-buscar` en la lista «Cliente». Comprobar en la web que se puede escribir, elegir y guardar. |
| 76 | `v5.2.6 - Sprint 5 - Buscador en Cotizaciones: producto de cada detalle` | `Views/Cotizaciones/Formulario.cshtml`: `data-buscar` en la lista «Producto de cada detalle». Comprobar en la web que se puede escribir, elegir y guardar. |
| 77 | `v5.2.6 - Sprint 5 - Buscador en Cotizaciones: producto (comprador)` | `Views/Cotizaciones/Solicitar.cshtml`: `data-buscar` en la lista «Producto (comprador)». Comprobar en la web que se puede escribir, elegir y guardar. |
| 78 | `v5.2.6 - Sprint 5 - Buscador en Entregas: pedido` | `Views/Entregas/Preparar.cshtml`: `data-buscar` en la lista «Pedido». Comprobar en la web que se puede escribir, elegir y guardar. |
| 79 | `v5.2.6 - Sprint 5 - Buscador en Entregas: responsable` | `Views/Entregas/Preparar.cshtml`: `data-buscar` en la lista «Responsable». Comprobar en la web que se puede escribir, elegir y guardar. |
| 80 | `v5.2.6 - Sprint 5 - Buscador en Entregas: ruta` | `Views/Entregas/Preparar.cshtml`: `data-buscar` en la lista «Ruta». Comprobar en la web que se puede escribir, elegir y guardar. |
| 81 | `v5.2.6 - Sprint 5 - Buscador en Entregas: responsable` | `Views/Entregas/Reasignar.cshtml`: `data-buscar` en la lista «Responsable». Comprobar en la web que se puede escribir, elegir y guardar. |
| 82 | `v5.2.6 - Sprint 5 - Buscador en Entregas: ruta` | `Views/Entregas/Reasignar.cshtml`: `data-buscar` en la lista «Ruta». Comprobar en la web que se puede escribir, elegir y guardar. |
| 83 | `v5.2.6 - Sprint 5 - Buscador en Frio: lote` | `Views/Frio/Registrar.cshtml`: `data-buscar` en la lista «Lote». Comprobar en la web que se puede escribir, elegir y guardar. |
| 84 | `v5.2.6 - Sprint 5 - Buscador en Frio: entrega` | `Views/Frio/Registrar.cshtml`: `data-buscar` en la lista «Entrega». Comprobar en la web que se puede escribir, elegir y guardar. |
| 85 | `v5.2.6 - Sprint 5 - Buscador en Frio: cámara` | `Views/Frio/Registrar.cshtml`: `data-buscar` en la lista «Cámara». Comprobar en la web que se puede escribir, elegir y guardar. |
| 86 | `v5.2.6 - Sprint 5 - Buscador en Pedidos: cargo` | `Views/Pedidos/Resolver.cshtml`: `data-buscar` en la lista «Cargo». Comprobar en la web que se puede escribir, elegir y guardar. |
| 87 | `v5.2.6 - Sprint 5 - Buscador en Produccion: animal` | `Views/Produccion/Nueva.cshtml`: `data-buscar` en la lista «Animal». Comprobar en la web que se puede escribir, elegir y guardar. |
| 88 | `v5.2.6 - Sprint 5 - Buscador en Produccion: producto previsto` | `Views/Produccion/Nueva.cshtml`: `data-buscar` en la lista «Producto previsto». Comprobar en la web que se puede escribir, elegir y guardar. |
| 89 | `v5.2.6 - Sprint 5 - Buscador en Produccion: producto del resultado` | `Views/Produccion/Confirmar.cshtml`: `data-buscar` en la lista «Producto del resultado». Comprobar en la web que se puede escribir, elegir y guardar. |
| 90 | `v5.2.6 - Sprint 5 - Buscador en Produccion: existencia` | `Views/Produccion/Consumo.cshtml`: `data-buscar` en la lista «Existencia». Comprobar en la web que se puede escribir, elegir y guardar. |
| 91 | `v5.2.6 - Sprint 5 - Buscador en Productos: clasificación` | `Views/Productos/Formulario.cshtml`: `data-buscar` en la lista «Clasificación». Comprobar en la web que se puede escribir, elegir y guardar. |
| 92 | `v5.2.6 - Sprint 5 - Buscador en Reportes: producto` | `Views/Reportes/Index.cshtml`: `data-buscar` en la lista «Producto». Comprobar en la web que se puede escribir, elegir y guardar. |
| 93 | `v5.2.6 - Sprint 5 - Buscador en Reportes: clasificación` | `Views/Reportes/Index.cshtml`: `data-buscar` en la lista «Clasificación». Comprobar en la web que se puede escribir, elegir y guardar. |
| 94 | `v5.2.6 - Sprint 5 - Buscador en Reportes: cliente` | `Views/Reportes/Index.cshtml`: `data-buscar` en la lista «Cliente». Comprobar en la web que se puede escribir, elegir y guardar. |
| 95 | `v5.2.6 - Sprint 5 - Buscador en Rutas: transporte` | `Views/Rutas/Nueva.cshtml`: `data-buscar` en la lista «Transporte». Comprobar en la web que se puede escribir, elegir y guardar. |
| 96 | `v5.2.6 - Sprint 5 - Buscador en Rutas: responsable` | `Views/Rutas/Nueva.cshtml`: `data-buscar` en la lista «Responsable». Comprobar en la web que se puede escribir, elegir y guardar. |
| 97 | `v5.2.6 - Sprint 5 - Buscador en Seguimientos: cliente` | `Views/Seguimientos/Index.cshtml`: `data-buscar` en la lista «Cliente». Comprobar en la web que se puede escribir, elegir y guardar. |
| 98 | `v5.2.6 - Sprint 5 - Buscador en Auditoria: módulo` | `Views/Auditoria/Index.cshtml`: `data-buscar` en la lista «Módulo». Incluye la fila v5.2.6 en `README.md`. |

#### S-H · Cámaras y evidencias de prueba (documentación)

Repositorio **SGCPdocumentacion** · rama `sprint5/p2-documentacion-pendientes` · versión **v5.2.0** · título del PR: `v5.2.0 - Sprint 5 - Cámaras y evidencias de prueba (documentación)`

**Tabla 12**

*Commits del PR S-H*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 99 | `v5.2.0 - Sprint 5 - Guía de cámaras y ubicaciones` | `00_Definicion/Camaras_y_ubicaciones.md`: qué es una cámara, cómo se calcula la ocupación, cómo se migraron los textos y qué pasa con el control de frío. |
| 100 | `v5.2.0 - Sprint 5 - Evidencias de prueba en la web de pesaje, producción, cámaras y buscador` | `00_Definicion/Evidencias_Pendientes_Sprint5/Sebastian/`: capturas con nombre descriptivo y un `LEEME.md` que dice qué demuestra cada una. Incluye la fila v5.2.0 en `README.md`. |

## 4. Sofía: eliminar cualquier registro

**Tabla 13**

*PR en el orden en que se abren*

| PR | Repositorio | Versión | Commits | Contenido |
|---|---|---|---|---|
| F-A | SGCPapi | v5.3.0 | 9 | Base de la eliminación (API) |
| F-B | SGCPuiweb | v5.3.0 | 2 | Base de la eliminación (web) |
| F-C | SGCPapi | v5.3.1 | 18 | Eliminar datos maestros (API) |
| F-D | SGCPuiweb | v5.3.1 | 18 | Eliminar datos maestros (web) |
| F-E | SGCPapi | v5.3.2 | 14 | Eliminar registros de operación (API) |
| F-F | SGCPuiweb | v5.3.2 | 14 | Eliminar registros de operación (web) |
| F-G | SGCPapi | v5.3.3 | 14 | Eliminar registros comerciales (API) |
| F-H | SGCPuiweb | v5.3.3 | 14 | Eliminar registros comerciales (web) |
| F-I | SGCPapi | v5.3.4 | 2 | Papelera (API) |
| F-J | SGCPuiweb | v5.3.4 | 1 | Papelera (web) |
| F-K | SGCPdocumentacion | v5.3.0 | 2 | Eliminación de registros (documentación) |

### 4.1 Qué pasa y qué se espera

Hoy solo los clientes tienen `DELETE` (`Controllers/ClientesController.cs:83`), y la web ni siquiera lo usa. Todo lo demás se desactiva, se anula o se rechaza, también para el superadministrador. En Web III se perdieron 10 puntos por no tener CRUD completo. Se espera que **todo registro tenga «Eliminar»**, con dos modos:

- **Borrado físico** cuando nada lo referencia: el registro desaparece de la base.
- **Borrado lógico** cuando tiene historial: se marca `EliminadoEn`, `EliminadoPorId` y `MotivoEliminacion`; deja de aparecer en los listados y no se puede usar en operaciones nuevas, pero los pedidos, saldos y reportes viejos lo siguen mostrando. Se puede ver y restaurar desde la papelera.

Lo que mueve dinero o stock no se borra a escondidas: un pago, un cargo o una entrada vigente primero se **anulan** con sus reglas de siempre y después se marcan como eliminados, así los saldos y el stock no cambian solos. Las reglas de negocio valen para todos los perfiles: el permiso dice **quién** puede eliminar y la tabla 6 dice **qué** se puede eliminar.

### 4.2 Decisiones ya tomadas

- **Sin filtro global de EF Core.** Un `HasQueryFilter` ocultaría el producto de un pedido viejo cuando se carga con `Include`, y el pedido perdería sus detalles. Por eso los listados y las operaciones nuevas filtran con `.Vigentes()` y las consultas de historial no lo usan.
- **Permiso nuevo `registros.eliminar`**, solo para SUPERADMIN y PROPIETARIO. El `DELETE` de clientes que ya existe pasa a exigirlo.
- **El motivo es obligatorio** (la regla de `Validar.Motivo`: no vacío y hasta 1000 caracteres) y queda en la auditoría.
- **En esta ronda no hay purga automática ni anonimización.** Un proceso que borre periódicamente lo eliminado se llevaría historia de la que dependen los saldos. Queda escrito en la guía como trabajo futuro.

**Tabla 14**

*Regla de eliminación de cada registro*

| Registro | Borrado físico cuando | Borrado lógico cuando | Se rechaza cuando |
|---|---|---|---|
| clasificación | No tiene productos | Todos sus productos ya están eliminados | Tiene productos vigentes: `CLASIFICACION_CON_PRODUCTOS`, con sus nombres |
| producto | Sin precios, detalles, lotes, existencias, previsiones ni resultados | Tiene historial | Tiene existencia física o pedidos abiertos: `PRODUCTO_CON_EXISTENCIA` / `PRODUCTO_CON_PEDIDOS` |
| precio | La vigencia todavía no empezó | La vigencia ya rigió | Es la única vigencia actual del producto: `PRECIO_VIGENTE_UNICO` |
| cliente | Sin cotizaciones, pedidos, pagos ni cuenta (como hoy) | Tiene historial; su cuenta de comprador se desactiva | Tiene pedidos abiertos o saldo: reutiliza `VerificarDependenciasAsync` |
| usuario | Nunca inició sesión ni es responsable de nada | Tiene historial; se cierran sus sesiones | Es tu propia cuenta o el último superadministrador activo |
| transporte | No tiene rutas | Tiene rutas | Está en una ruta EN_REPARTO |
| ruta | No tiene entregas | Tiene entregas | Está EN_REPARTO |
| animal | Sin controles sanitarios ni órdenes | Tiene historial | Tiene una orden PLANIFICADA o EN_PROCESO |
| control sanitario | Es el último del animal y el animal no fue faenado; el animal vuelve al estado del control anterior | — | No es el último, o el animal ya tiene orden: `CONTROL_SANITARIO_CON_HISTORIAL` |
| orden de producción | PLANIFICADA o ANULADA sin consumos ni resultados (se borran sus previsiones) | CONFIRMADA o ANULADA con historial | EN_PROCESO: `ORDEN_EN_PROCESO` |
| lote | Sin pesaje, existencias ni movimientos | Su existencia está en cero y no tiene reservas activas | Tiene stock: `LOTE_CON_STOCK`, con los kg |
| pesaje | Sin entrada de inventario (el lote se puede volver a pesar) | Su entrada fue anulada | Su entrada está vigente: anularla primero |
| entrada de inventario | — | Anulada; si está vigente, se anula con el mismo motivo (reglas de `AnularEntrada`) y se marca | Lo que hoy impide anularla |
| reserva | — | LIBERADA; si está activa, se libera con el motivo y se marca | Ya se despachó |
| control de frío | ACEPTADO, sin bloqueos | RECHAZADO que bloqueó lotes (los lotes siguen bloqueados) | — |
| incidencia | — | Resuelta | Abierta: `INCIDENCIA_ABIERTA` (resolverla primero) |
| cotización | BORRADOR o solicitud sin versiones ni pedido | Rechazada, vencida o aceptada sin pedido vigente | Tiene un pedido vigente |
| pedido | — | CANCELADO o CERRADO | Abierto: cancelarlo primero, con motivo |
| cargo | — | Anulado; si está vigente y sin pagos, se anula y se marca | Tiene pagos aplicados: `CARGO_CON_PAGOS` |
| pago | Sin aplicaciones ni seña | Anulado; si está vigente, se anula con el motivo (reglas de `AnularPago`) y se marca | Lo que hoy impide anularlo |
| seña | — | Resuelta | Sin resolver: `SENA_SIN_RESOLVER` |
| seguimiento de cobro | Sin gestiones | Cerrado | Abierto con gestiones |
| entrega | PREPARADA (el pedido vuelve a quedar sin entrega) | ENTREGADA, CANCELADA u OBSERVADA ya resuelta | DESPACHADA en curso: `ENTREGA_EN_CURSO` |

Las cámaras, que crea Sebastián, siguen la misma regla: borrado físico si nunca tuvieron existencias ni controles, borrado lógico si tienen historial y rechazo si tienen stock.

### 4.3 Probar en la web

Con `prueba.propietario`, en cada una de las 23 pantallas de la tabla de commits:

1. Crear un registro nuevo y eliminarlo enseguida: «Se eliminó definitivamente.» y no aparece en ningún lado.
2. Eliminar uno con historial (por ejemplo, un producto con pedidos): «Se movió a la papelera porque tiene: pedidos.». Desaparece del listado y de las listas para elegir, pero el pedido viejo sigue mostrando el producto.
3. Intentar eliminar algo que la tabla 6 rechaza: el mensaje dice qué hacer primero.
4. Papelera: aparece lo del paso 2; restaurarlo y comprobar que vuelve al listado.
5. Con `prueba.ventas` el botón «Eliminar» no aparece, y entrar por la dirección lleva a «Sin permiso».
6. Auditoría: cada eliminación aparece con el modo y el motivo.

### 4.4 Commits de Sofía

#### F-A · Base de la eliminación (API)

Repositorio **SGCPapi** · rama `sprint5/p3-eliminacion-base-api` · versión **v5.3.0** · título del PR: `v5.3.0 - Sprint 5 - Base de la eliminación (API)`

**Tabla 15**

*Commits del PR F-A*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 1 | `v5.3.0 - Sprint 5 - Eliminación: interfaz IEliminable` | `Dominio/IEliminable.cs`: `DateTime? EliminadoEn`, `Guid? EliminadoPorId` y `string MotivoEliminacion`. |
| 2 | `v5.3.0 - Sprint 5 - Eliminación: las entidades eliminables implementan IEliminable` | Las 23 entidades de la tabla 6. No se agrega a `Permiso`, `Rol`, `Sesion`, `RegistroAuditoria`, `MovimientoStock` ni `AplicacionPago`: son historia que no se elimina. |
| 3 | `v5.3.0 - Sprint 5 - Eliminación: consultas con Vigentes()` | `Comun/Consultas.cs`: extensión `Vigentes<T>() where T : IEliminable` que filtra `EliminadoEn == null`. **No** se usa un filtro global de EF Core (ver 4.2). |
| 4 | `v5.3.0 - Sprint 5 - Migración MySQL de las columnas de eliminación` | `dotnet ef migrations add EliminacionLogica --project src/SGCP.Api --context SgcpContext --output-dir Datos/Migraciones`. |
| 5 | `v5.3.0 - Sprint 5 - Migración SQL Server de las columnas de eliminación` | Lo mismo con `--context SgcpContextSqlServer --output-dir Datos/MigracionesSqlServer`. |
| 6 | `v5.3.0 - Sprint 5 - Permiso registros.eliminar para superadministrador y propietario` | `Datos/DatosIniciales.cs:27-41`. Comprobar que una base ya creada también recibe el permiso al arrancar (la siembra es idempotente; si no lo agrega a roles existentes, corregirlo ahí). |
| 7 | `v5.3.0 - Sprint 5 - Eliminación: servicio común` | `Servicios/ServicioEliminacion.cs`: recibe la entidad, el motivo y la lista de vínculos. Si no hay vínculos, la borra físicamente (y también a sus hijos propios, porque las claves foráneas son `Restrict`). Si hay vínculos, la marca como eliminada. Registra `ELIMINAR_FISICO` o `ELIMINAR_LOGICO` en la auditoría, con el motivo. |
| 8 | `v5.3.0 - Sprint 5 - Eliminación: respuesta y código REGISTRO_ELIMINADO` | `Contratos/Respuestas`: `EliminacionRespuesta(string Modo, string[] Vinculos)` con `Modo` FISICO o LOGICO. `Validar.NoEliminado(...)` responde `REGISTRO_ELIMINADO` (409) cuando una operación nueva usa algo eliminado. |
| 9 | `v5.3.0 - Sprint 5 - Verificador: base de la eliminación` | Archivo nuevo `tests/SGCP.Verificacion/Eliminacion.cs`, llamado desde `Program.cs` después de `SolicitudComprador.Ejecutar`. Sin el permiso responde 403; sin motivo responde 400. Incluye la fila v5.3.0 en `README.md`. |

#### F-B · Base de la eliminación (web)

Repositorio **SGCPuiweb** · rama `sprint5/p3-eliminacion-base-web` · versión **v5.3.0** · título del PR: `v5.3.0 - Sprint 5 - Base de la eliminación (web)`

**Tabla 16**

*Commits del PR F-B*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 10 | `v5.3.0 - Sprint 5 - Eliminación: método Eliminar en el cliente de la API y confirmación con motivo` | `Services/ClienteApiBase.cs`: `Eliminar(ruta, motivo)` hace DELETE con `?motivo=` y devuelve `EliminacionDto`. Reutiliza `Views/Shared/Confirmacion.cshtml` con `MotivoRequerido = true` y el texto «Si el registro tiene historial, se ocultará y quedará en la papelera». |
| 11 | `v5.3.0 - Sprint 5 - Eliminación: mensaje según el resultado y botón solo con permiso` | «Se eliminó definitivamente.» o «Se movió a la papelera porque tiene: pedidos, pagos.» (a partir de `Vinculos`), y un helper en `Views/Shared` que comprueba `User.HasClaim("permiso", "registros.eliminar")`. Incluye la fila v5.3.0 en `README.md`. |

#### F-C · Eliminar datos maestros (API)

Repositorio **SGCPapi** · rama `sprint5/p3-eliminar-maestros-api` · versión **v5.3.1** · título del PR: `v5.3.1 - Sprint 5 - Eliminar datos maestros (API)`

**Tabla 17**

*Commits del PR F-C*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 12 | `v5.3.1 - Sprint 5 - Eliminar clasificación: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/clasificaciones/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 13 | `v5.3.1 - Sprint 5 - Verificador: eliminar clasificación` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 14 | `v5.3.1 - Sprint 5 - Eliminar producto: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/productos/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 15 | `v5.3.1 - Sprint 5 - Verificador: eliminar producto` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 16 | `v5.3.1 - Sprint 5 - Eliminar precio: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/precios/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 17 | `v5.3.1 - Sprint 5 - Verificador: eliminar precio` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 18 | `v5.3.1 - Sprint 5 - Eliminar cliente: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/clientes/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 19 | `v5.3.1 - Sprint 5 - Verificador: eliminar cliente` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 20 | `v5.3.1 - Sprint 5 - Eliminar usuario: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/usuarios/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 21 | `v5.3.1 - Sprint 5 - Verificador: eliminar usuario` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 22 | `v5.3.1 - Sprint 5 - Eliminar transporte: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/transportes/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 23 | `v5.3.1 - Sprint 5 - Verificador: eliminar transporte` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 24 | `v5.3.1 - Sprint 5 - Eliminar ruta: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/rutas/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 25 | `v5.3.1 - Sprint 5 - Verificador: eliminar ruta` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 26 | `v5.3.1 - Sprint 5 - Eliminar animal: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/animales/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 27 | `v5.3.1 - Sprint 5 - Verificador: eliminar animal` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 28 | `v5.3.1 - Sprint 5 - Eliminar control sanitario: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/animales/{animalId}/controles-sanitarios/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 29 | `v5.3.1 - Sprint 5 - Verificador: eliminar control sanitario` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. Incluye la fila v5.3.1 en `README.md`. |

#### F-D · Eliminar datos maestros (web)

Repositorio **SGCPuiweb** · rama `sprint5/p3-eliminar-maestros-web` · versión **v5.3.1** · título del PR: `v5.3.1 - Sprint 5 - Eliminar datos maestros (web)`

**Tabla 18**

*Commits del PR F-D*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 30 | `v5.3.1 - Sprint 5 - Eliminar clasificación: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 31 | `v5.3.1 - Sprint 5 - Eliminar clasificación: botón en la pantalla` | `Views/Clasificaciones/Index.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 32 | `v5.3.1 - Sprint 5 - Eliminar producto: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 33 | `v5.3.1 - Sprint 5 - Eliminar producto: botón en la pantalla` | `Views/Productos/Index.cshtml y Productos/Detalle.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 34 | `v5.3.1 - Sprint 5 - Eliminar precio: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 35 | `v5.3.1 - Sprint 5 - Eliminar precio: botón en la pantalla` | `Views/Precios/Historial.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 36 | `v5.3.1 - Sprint 5 - Eliminar cliente: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 37 | `v5.3.1 - Sprint 5 - Eliminar cliente: botón en la pantalla` | `Views/Clientes/Index.cshtml y Clientes/Detalle.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 38 | `v5.3.1 - Sprint 5 - Eliminar usuario: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 39 | `v5.3.1 - Sprint 5 - Eliminar usuario: botón en la pantalla` | `Views/Usuarios/Index.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 40 | `v5.3.1 - Sprint 5 - Eliminar transporte: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 41 | `v5.3.1 - Sprint 5 - Eliminar transporte: botón en la pantalla` | `Views/Transportes/Index.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 42 | `v5.3.1 - Sprint 5 - Eliminar ruta: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 43 | `v5.3.1 - Sprint 5 - Eliminar ruta: botón en la pantalla` | `Views/Rutas/Index.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 44 | `v5.3.1 - Sprint 5 - Eliminar animal: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 45 | `v5.3.1 - Sprint 5 - Eliminar animal: botón en la pantalla` | `Views/Sanidad/Index.cshtml y Sanidad/Detalle.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 46 | `v5.3.1 - Sprint 5 - Eliminar control sanitario: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 47 | `v5.3.1 - Sprint 5 - Eliminar control sanitario: botón en la pantalla` | `Views/Sanidad/Detalle.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). Incluye la fila v5.3.1 en `README.md`. |

#### F-E · Eliminar registros de operación (API)

Repositorio **SGCPapi** · rama `sprint5/p3-eliminar-operacion-api` · versión **v5.3.2** · título del PR: `v5.3.2 - Sprint 5 - Eliminar registros de operación (API)`

**Tabla 19**

*Commits del PR F-E*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 48 | `v5.3.2 - Sprint 5 - Eliminar orden de producción: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/ordenes-produccion/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 49 | `v5.3.2 - Sprint 5 - Verificador: eliminar orden de producción` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 50 | `v5.3.2 - Sprint 5 - Eliminar lote: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/lotes/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 51 | `v5.3.2 - Sprint 5 - Verificador: eliminar lote` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 52 | `v5.3.2 - Sprint 5 - Eliminar pesaje: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/pesajes/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 53 | `v5.3.2 - Sprint 5 - Verificador: eliminar pesaje` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 54 | `v5.3.2 - Sprint 5 - Eliminar entrada de inventario: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/entradas-inventario/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 55 | `v5.3.2 - Sprint 5 - Verificador: eliminar entrada de inventario` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 56 | `v5.3.2 - Sprint 5 - Eliminar reserva: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/reservas/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 57 | `v5.3.2 - Sprint 5 - Verificador: eliminar reserva` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 58 | `v5.3.2 - Sprint 5 - Eliminar control de frío: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/controles-frio/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 59 | `v5.3.2 - Sprint 5 - Verificador: eliminar control de frío` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 60 | `v5.3.2 - Sprint 5 - Eliminar incidencia: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/incidencias/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 61 | `v5.3.2 - Sprint 5 - Verificador: eliminar incidencia` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. Incluye la fila v5.3.2 en `README.md`. |

#### F-F · Eliminar registros de operación (web)

Repositorio **SGCPuiweb** · rama `sprint5/p3-eliminar-operacion-web` · versión **v5.3.2** · título del PR: `v5.3.2 - Sprint 5 - Eliminar registros de operación (web)`

**Tabla 20**

*Commits del PR F-F*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 62 | `v5.3.2 - Sprint 5 - Eliminar orden de producción: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 63 | `v5.3.2 - Sprint 5 - Eliminar orden de producción: botón en la pantalla` | `Views/Produccion/Index.cshtml y Produccion/Detalle.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 64 | `v5.3.2 - Sprint 5 - Eliminar lote: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 65 | `v5.3.2 - Sprint 5 - Eliminar lote: botón en la pantalla` | `Views/Almacen/Existencias.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 66 | `v5.3.2 - Sprint 5 - Eliminar pesaje: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 67 | `v5.3.2 - Sprint 5 - Eliminar pesaje: botón en la pantalla` | `Views/Almacen/Pesajes.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 68 | `v5.3.2 - Sprint 5 - Eliminar entrada de inventario: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 69 | `v5.3.2 - Sprint 5 - Eliminar entrada de inventario: botón en la pantalla` | `Views/Almacen/Entradas.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 70 | `v5.3.2 - Sprint 5 - Eliminar reserva: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 71 | `v5.3.2 - Sprint 5 - Eliminar reserva: botón en la pantalla` | `Views/Almacen/Pedidos.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 72 | `v5.3.2 - Sprint 5 - Eliminar control de frío: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 73 | `v5.3.2 - Sprint 5 - Eliminar control de frío: botón en la pantalla` | `Views/Frio/Index.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 74 | `v5.3.2 - Sprint 5 - Eliminar incidencia: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 75 | `v5.3.2 - Sprint 5 - Eliminar incidencia: botón en la pantalla` | `Views/Incidencias/Index.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). Incluye la fila v5.3.2 en `README.md`. |

#### F-G · Eliminar registros comerciales (API)

Repositorio **SGCPapi** · rama `sprint5/p3-eliminar-comercial-api` · versión **v5.3.3** · título del PR: `v5.3.3 - Sprint 5 - Eliminar registros comerciales (API)`

**Tabla 21**

*Commits del PR F-G*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 76 | `v5.3.3 - Sprint 5 - Eliminar cotización: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/cotizaciones/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 77 | `v5.3.3 - Sprint 5 - Verificador: eliminar cotización` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 78 | `v5.3.3 - Sprint 5 - Eliminar pedido: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/pedidos/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 79 | `v5.3.3 - Sprint 5 - Verificador: eliminar pedido` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 80 | `v5.3.3 - Sprint 5 - Eliminar cargo: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/cargos/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 81 | `v5.3.3 - Sprint 5 - Verificador: eliminar cargo` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 82 | `v5.3.3 - Sprint 5 - Eliminar pago: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/pagos/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 83 | `v5.3.3 - Sprint 5 - Verificador: eliminar pago` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 84 | `v5.3.3 - Sprint 5 - Eliminar seña: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/senas/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 85 | `v5.3.3 - Sprint 5 - Verificador: eliminar seña` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 86 | `v5.3.3 - Sprint 5 - Eliminar seguimiento de cobro: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/seguimientos-cobro/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 87 | `v5.3.3 - Sprint 5 - Verificador: eliminar seguimiento de cobro` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. |
| 88 | `v5.3.3 - Sprint 5 - Eliminar entrega: regla y endpoint` | Método `Eliminar` en su servicio con la regla de la tabla 6 y `[HttpDelete]` en `api/v1/entregas/{id}?motivo=`, con `registros.eliminar`. Los listados y las operaciones nuevas lo excluyen con `.Vigentes()`. |
| 89 | `v5.3.3 - Sprint 5 - Verificador: eliminar entrega` | En `tests/SGCP.Verificacion/Eliminacion.cs`: un caso físico, uno lógico (si la tabla 6 lo admite) y el error cuando no se puede, comprobando `modo`, `codigo` y que el listado ya no lo muestra. Incluye la fila v5.3.3 en `README.md`. |

#### F-H · Eliminar registros comerciales (web)

Repositorio **SGCPuiweb** · rama `sprint5/p3-eliminar-comercial-web` · versión **v5.3.3** · título del PR: `v5.3.3 - Sprint 5 - Eliminar registros comerciales (web)`

**Tabla 22**

*Commits del PR F-H*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 90 | `v5.3.3 - Sprint 5 - Eliminar cotización: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 91 | `v5.3.3 - Sprint 5 - Eliminar cotización: botón en la pantalla` | `Views/Cotizaciones/Index.cshtml y Cotizaciones/Detalle.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 92 | `v5.3.3 - Sprint 5 - Eliminar pedido: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 93 | `v5.3.3 - Sprint 5 - Eliminar pedido: botón en la pantalla` | `Views/Pedidos/Index.cshtml y Pedidos/Detalle.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 94 | `v5.3.3 - Sprint 5 - Eliminar cargo: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 95 | `v5.3.3 - Sprint 5 - Eliminar cargo: botón en la pantalla` | `Views/Pedidos/Detalle.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 96 | `v5.3.3 - Sprint 5 - Eliminar pago: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 97 | `v5.3.3 - Sprint 5 - Eliminar pago: botón en la pantalla` | `Views/Cobranza/Index.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 98 | `v5.3.3 - Sprint 5 - Eliminar seña: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 99 | `v5.3.3 - Sprint 5 - Eliminar seña: botón en la pantalla` | `Views/Cobranza/Senas.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 100 | `v5.3.3 - Sprint 5 - Eliminar seguimiento de cobro: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 101 | `v5.3.3 - Sprint 5 - Eliminar seguimiento de cobro: botón en la pantalla` | `Views/Seguimientos/Index.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). |
| 102 | `v5.3.3 - Sprint 5 - Eliminar entrega: acción en el controlador` | Acción `Eliminar` (GET muestra la confirmación y POST llama a `api.Eliminar`) en el controlador de esa pantalla. |
| 103 | `v5.3.3 - Sprint 5 - Eliminar entrega: botón en la pantalla` | `Views/Entregas/Index.cshtml`: botón «Eliminar» visible solo con `registros.eliminar`, y el mensaje según el resultado (físico, lógico o error). Incluye la fila v5.3.3 en `README.md`. |

#### F-I · Papelera (API)

Repositorio **SGCPapi** · rama `sprint5/p3-papelera-api` · versión **v5.3.4** · título del PR: `v5.3.4 - Sprint 5 - Papelera (API)`

**Tabla 23**

*Commits del PR F-I*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 104 | `v5.3.4 - Sprint 5 - Papelera: listado de lo eliminado` | `Controllers/PapeleraController.cs`, GET `api/v1/papelera?tipo=&busqueda=`: tipo, código o nombre, fecha, quién y motivo. Con `registros.eliminar`. |
| 105 | `v5.3.4 - Sprint 5 - Papelera: restaurar, con su prueba` | POST `api/v1/papelera/{tipo}/{id}/restaurar`. Rechaza con mensaje si el código ya lo usa otro registro vigente. Restaurar un pago o un cargo **no** los des-anula. En `Eliminacion.cs`: eliminar, ver en la papelera, restaurar y volver a ver en el listado normal. Incluye la fila v5.3.4 en `README.md`. |

#### F-J · Papelera (web)

Repositorio **SGCPuiweb** · rama `sprint5/p3-papelera-web` · versión **v5.3.4** · título del PR: `v5.3.4 - Sprint 5 - Papelera (web)`

**Tabla 24**

*Commits del PR F-J*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 106 | `v5.3.4 - Sprint 5 - Papelera: entrada en el menú, listado y restaurar con confirmación` | `Views/Papelera/Index.cshtml`, en CONSULTAS, con filtro por tipo y búsqueda. Botón «Restaurar» con `Confirmacion`; el error de la API aparece en la pantalla. Incluye la fila v5.3.4 en `README.md`. |

#### F-K · Eliminación de registros (documentación)

Repositorio **SGCPdocumentacion** · rama `sprint5/p3-documentacion-eliminacion` · versión **v5.3.0** · título del PR: `v5.3.0 - Sprint 5 - Eliminación de registros (documentación)`

**Tabla 25**

*Commits del PR F-K*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 107 | `v5.3.0 - Sprint 5 - Guía de eliminación de registros` | `00_Definicion/Eliminacion_de_registros.md`: la tabla 6 explicada con un ejemplo por registro. |
| 108 | `v5.3.0 - Sprint 5 - Evidencias de prueba en la web de la eliminación` | `00_Definicion/Evidencias_Pendientes_Sprint5/Sofia/` con un `LEEME.md`. Incluye la fila v5.3.0 en `README.md`. |

## 5. Victor: errores que dicen dónde está el problema y tablero comercial

**Tabla 26**

*PR en el orden en que se abren*

| PR | Repositorio | Versión | Commits | Contenido |
|---|---|---|---|---|
| V-A | SGCPapi | v5.4.5 | 1 | Paquete con vulnerabilidad conocida (API) · urgente |
| V-B | SGCPapi | v5.4.6 | 4 | Errores que dicen dónde está el problema: base (API) |
| V-C | SGCPuiweb | v5.4.3 | 5 | Errores que dicen dónde está el problema (web) |
| V-D | SGCPapi | v5.4.7 | 17 | Errores con detalle: acceso, catálogo, clientes, usuarios y precios (API) |
| V-E | SGCPapi | v5.4.8 | 23 | Errores con detalle: cotizaciones, pedidos y finanzas (API) |
| V-F | SGCPapi | v5.4.9 | 24 | Errores con detalle: entregas, inventario, producción y reportes (API) |
| V-G | SGCPapi | v5.4.10 | 13 | Tablero comercial (API) |
| V-H | SGCPuiweb | v5.4.4 | 12 | Tablero comercial (web) |
| V-I | SGCPdocumentacion | v5.4.0 | 2 | Tablero y mensajes de error (documentación) |

### 5.1 Primero: el paquete con vulnerabilidad (V-A)

El 11 de diciembre, `dotnet build SGCPapi.sln --configuration Release --warnaserror` falla con «NU1903: El paquete Microsoft.Bcl.Cryptography 10.0.2 tiene una vulnerabilidad de gravedad alta conocida» (GHSA-jhxf-6qff-p2jg). Llega como dependencia indirecta y la corrige la versión 10.0.16. Con una referencia directa a esa versión en `src/SGCP.Api/SGCP.Api.csproj`, la compilación vuelve a «0 Errores»: se comprobó sobre una copia de `main`. Va antes que todo porque las dos CI de la API (`sprint1-mysql.yml` y `sqlserver.yml`) compilan con `--warnaserror`.

### 5.2 Errores con detalle

**Qué pasa.** La API ya puede devolver `detalles` (`Comun/ReglaException.cs:3`, `Comun/ErroresMiddleware.cs:12`), pero ninguna regla los llena, y la web solo lee `codigo` y `mensaje` (`Services/ClienteApiBase.cs:42-51`) y pone todo arriba del formulario (`Controllers/GestionControllerBase.cs:10`). Hay 275 errores de regla en 104 métodos, y muchos dicen «no encontrado» o «inválido» sin decir cuál.

**Qué se espera.** Cada error dice el **registro** (código o nombre), el **campo**, el **motivo** y **qué hacer**, y en la web aparece junto al campo. Algunos ejemplos:

**Tabla 27**

*Cómo cambian los mensajes*

| Hoy | Después |
|---|---|
| Pedido no encontrado. | No existe el pedido PED-0042. Puede haber sido eliminado; búscalo en la papelera. |
| El cargo tiene pagos aplicados; requiere resolución comercial. | El cargo “Costilla · pedido PED-0042” tiene Bs 120 pagados. Anula primero los pagos REC-0007 y REC-0009. |
| Revisa los campos del formulario. | Revisa 2 campos: Cantidad y Fecha prevista. |
| La previsión requiere producto activo, familia y unidad compatibles. | (Lo resuelve Sebastián en S-C, con un mensaje por causa.) |

En el inicio de sesión (`ServicioAutenticacion.Acceder`) el mensaje **no** dice si el usuario existe o si falló la clave: eso ayudaría a adivinar cuentas. Se mantiene «Usuario o contraseña incorrectos.» y solo se agrega el detalle de bloqueo cuando corresponde.

**Probar en la web:** por cada PR de mensajes, provocar al menos un error por archivo y capturarlo. Por ejemplo: Productos con un código repetido (el error en «Código»), Cotización con una fecha de vigencia pasada (el error en «Vigente hasta») y Pago mayor que el saldo (el error en «Importe», con el saldo en el mensaje).

### 5.3 Tablero comercial

**Qué pasa.** La pantalla de inicio (`Views/Inicio/Index.cshtml`, alimentada por `ResumenController`) muestra cuatro conteos y los últimos pedidos. El dueño no ve cuánto cobró ni cuánto vendió en el día.

**Qué se espera.** Un tablero como el de la figura 1, con las definiciones de la tabla siguiente. La figura es una maqueta con números de ejemplo: lo que se copia es la disposición, los bloques y los colores (los de `site.css`), no los números.

![Figura 1. Maqueta del tablero comercial del SGCP](../Sprint5/Maqueta_Tablero_CRM_SGCP.png)

*Figura 1.* Maqueta del tablero comercial. Generada con `99_Herramientas/pendientes_sgcp/maqueta_tablero.py`; los números son de ejemplo.

**Tabla 28**

*Qué significa cada cifra del tablero*

| Cifra | Cómo se calcula | Qué no cuenta |
|---|---|---|
| Cobrado | Pagos no anulados con fecha del día (hora de Bolivia), **incluidas las señas**, recibidos en el local o al entregar. Separado por medio. | Pedidos sin pago; pagos anulados |
| Vendido | Cargos no anulados con fecha del día, de pedidos no cancelados. Separado por retiro en el local o a domicilio. | Cotizaciones; pedidos cancelados |
| Por cobrar | Cargos no anulados menos pagos aplicados no anulados (lo mismo que `saldos`). «Vencido» es lo que pasó su `CondicionPago.Vencimiento`. | Cargos anulados |
| Señas de hoy | Señas del día y cuántas siguen sin resolver. Ya están dentro de Cobrado; se muestran aparte solo como detalle. | — |

La seña cuenta como cobrada el día que se recibe, porque es dinero que entró. Si después se devuelve, el acuerdo de devolución queda en la seña y el tablero lo refleja el día de la devolución, no reescribiendo el día anterior.

**Probar en la web:** con `prueba.propietario`, registrar hoy un pago de Bs 100 en efectivo y una seña de Bs 50 por QR: Cobrado sube 150 (efectivo 100, QR 50) y Señas de hoy muestra 50. Confirmar un pedido de Bs 200: Vendido sube 200 y Por cobrar sube 200. Cambiar el rango de fechas y comprobar que el gráfico cambia. Entrar con `prueba.almacen`: solo se ven los bloques de inventario y alertas. Entrar como comprador: sigue viendo su resumen de siempre. Probar con la ventana angosta.

### 5.4 Commits de Victor

#### V-A · Paquete con vulnerabilidad conocida (API) · urgente

Repositorio **SGCPapi** · rama `sprint5/p4-paquete-vulnerable` · versión **v5.4.5** · título del PR: `v5.4.5 - Sprint 5 - Paquete con vulnerabilidad conocida (API) · urgente`

**Tabla 29**

*Commits del PR V-A*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 1 | `v5.4.5 - Sprint 5 - Seguridad: Microsoft.Bcl.Cryptography 10.0.16` | `src/SGCP.Api/SGCP.Api.csproj`: `<PackageReference Include="Microsoft.Bcl.Cryptography" Version="10.0.16" />`. Hoy `dotnet build --warnaserror` falla con NU1903 (aviso GHSA-jhxf-6qff-p2jg, CVE-2026-128145) y con eso falla la CI de todos. Incluye la fila v5.4.5 en `README.md`. |

#### V-B · Errores que dicen dónde está el problema: base (API)

Repositorio **SGCPapi** · rama `sprint5/p4-errores-base-api` · versión **v5.4.6** · título del PR: `v5.4.6 - Sprint 5 - Errores que dicen dónde está el problema: base (API)`

**Tabla 30**

*Commits del PR V-B*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 2 | `v5.4.6 - Sprint 5 - Errores: detalle estándar con campo, valor y motivo` | `Comun/DetalleError.cs`: `record DetalleError(string Campo, string? Valor, string Motivo)`. `ReglaException` ya acepta `params object[] detalles` (`Comun/ReglaException.cs:3`); agregar un atajo `ReglaException.EnCampo(codigo, mensaje, campo, valor, estado = 400)`. |
| 3 | `v5.4.6 - Sprint 5 - Errores: DATOS_INVALIDOS usa el mismo formato` | `Arranque.cs:73`: cada error de validación sale como `DetalleError` y el mensaje dice cuántos campos fallan y cuáles: «Revisa 2 campos: Cantidad y Fecha.» |
| 4 | `v5.4.6 - Sprint 5 - Errores: REGISTRO_DUPLICADO y CONFLICTO_DATOS con detalle` | `Comun/ErroresMiddleware.cs`: el campo repetido va en `DetalleError` y no como texto suelto. |
| 5 | `v5.4.6 - Sprint 5 - Verificador: forma de los errores` | Archivo nuevo `tests/SGCP.Verificacion/ErroresYTablero.cs`, llamado desde `Program.cs` después de `SolicitudComprador.Ejecutar`. Un 400 de validación y un 409 de regla traen `detalles[].campo`. Incluye la fila v5.4.6 en `README.md`. |

#### V-C · Errores que dicen dónde está el problema (web)

Repositorio **SGCPuiweb** · rama `sprint5/p4-errores-web` · versión **v5.4.3** · título del PR: `v5.4.3 - Sprint 5 - Errores que dicen dónde está el problema (web)`

**Tabla 31**

*Commits del PR V-C*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 6 | `v5.4.3 - Sprint 5 - Errores: la web lee los detalles de la API` | `Services/ClienteApiBase.cs:7` (`ApiException` con `Detalles`) y el bloque de las líneas 42-51, que hoy solo lee `codigo` y `mensaje`. |
| 7 | `v5.4.3 - Sprint 5 - Errores: cada error aparece junto a su campo` | `Controllers/GestionControllerBase.cs:10` (`Intentar`): `ModelState.AddModelError(campo, motivo)` por detalle, más el mensaje general arriba. Convierte `previsiones[0].productoId` en `Previsiones[0].ProductoId`. |
| 8 | `v5.4.3 - Sprint 5 - Errores: el resumen marca los campos con error` | `Views/Shared/_Mensajes.cshtml` y `wwwroot/css/site.css`: mensaje general arriba y borde de error en los campos. |
| 9 | `v5.4.3 - Sprint 5 - Errores: al enviar se enfoca el primer campo con error` | `wwwroot/js/site.js`. |
| 10 | `v5.4.3 - Sprint 5 - Verificador web: un error con detalle llega al campo correcto` | `tests/SGCP.Web.Verificacion/Program.cs`. Incluye la fila v5.4.3 en `README.md`. |

#### V-D · Errores con detalle: acceso, catálogo, clientes, usuarios y precios (API)

Repositorio **SGCPapi** · rama `sprint5/p4-errores-catalogo-acceso` · versión **v5.4.7** · título del PR: `v5.4.7 - Sprint 5 - Errores con detalle: acceso, catálogo, clientes, usuarios y precios (API)`

**Tabla 32**

*Commits del PR V-D*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 11 | `v5.4.7 - Sprint 5 - Errores con detalle: Validar · Cantidad, Dinero, FechaReal, Previstas y Motivo` | `Comun/Validar.cs`: cada `ReglaException` de Cantidad, Dinero, FechaReal, Previstas y Motivo lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 12 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioAutenticacion · Acceder` | `Servicios/ServicioAutenticacion.cs`: cada `ReglaException` de Acceder lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 13 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioAutenticacion · Registrar` | `Servicios/ServicioAutenticacion.cs`: cada `ReglaException` de Registrar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 14 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioAutenticacion · Restablecer` | `Servicios/ServicioAutenticacion.cs`: cada `ReglaException` de Restablecer lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 15 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioCatalogo · Clasificacion` | `Servicios/ServicioCatalogo.cs`: cada `ReglaException` de Clasificacion lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 16 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioCatalogo · EstadoClasificacion` | `Servicios/ServicioCatalogo.cs`: cada `ReglaException` de EstadoClasificacion lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 17 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioCatalogo · Producto` | `Servicios/ServicioCatalogo.cs`: cada `ReglaException` de Producto lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 18 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioCatalogo · EstadoProducto` | `Servicios/ServicioCatalogo.cs`: cada `ReglaException` de EstadoProducto lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 19 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioClientes · Guardar` | `Servicios/ServicioClientes.cs`: cada `ReglaException` de Guardar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 20 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioClientes · Estado y VerificarDependenciasAsync` | `Servicios/ServicioClientes.cs`: cada `ReglaException` de Estado y VerificarDependenciasAsync lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 21 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioUsuarios · Guardar` | `Servicios/ServicioUsuarios.cs`: cada `ReglaException` de Guardar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 22 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioUsuarios · VerificarGestion, Estado y ProtegerAdministrador` | `Servicios/ServicioUsuarios.cs`: cada `ReglaException` de VerificarGestion, Estado y ProtegerAdministrador lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 23 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioPrecios · Abrir` | `Servicios/ServicioPrecios.cs`: cada `ReglaException` de Abrir lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 24 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioPrecios · Validar` | `Servicios/ServicioPrecios.cs`: cada `ReglaException` de Validar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 25 | `v5.4.7 - Sprint 5 - Errores con detalle: ServicioPrecios · Editar y Finalizar` | `Servicios/ServicioPrecios.cs`: cada `ReglaException` de Editar y Finalizar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 26 | `v5.4.7 - Sprint 5 - Errores con detalle: controladores · los NO_ENCONTRADO de Clasificaciones, Clientes, Pedidos, Produccion, Productos, Usuarios y Entregas.Evidencia` | `Controllers/*Controller.cs`: cada `ReglaException` de los NO_ENCONTRADO de Clasificaciones, Clientes, Pedidos, Produccion, Productos, Usuarios y Entregas.Evidencia lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 27 | `v5.4.7 - Sprint 5 - Verificador: mensajes de acceso, catálogo, clientes, usuarios y precios` | En `tests/SGCP.Verificacion/ErroresYTablero.cs`: un caso por archivo del PR que comprueba `detalles[0].campo` y que el mensaje nombra el registro. Incluye la fila v5.4.7 en `README.md`. |

#### V-E · Errores con detalle: cotizaciones, pedidos y finanzas (API)

Repositorio **SGCPapi** · rama `sprint5/p4-errores-comercial` · versión **v5.4.8** · título del PR: `v5.4.8 - Sprint 5 - Errores con detalle: cotizaciones, pedidos y finanzas (API)`

**Tabla 33**

*Commits del PR V-E*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 28 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioCotizaciones · Solicitar` | `Servicios/ServicioCotizaciones.cs`: cada `ReglaException` de Solicitar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 29 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioCotizaciones · Guardar` | `Servicios/ServicioCotizaciones.cs`: cada `ReglaException` de Guardar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 30 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioCotizaciones · Cambiar` | `Servicios/ServicioCotizaciones.cs`: cada `ReglaException` de Cambiar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 31 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioCotizaciones · NuevaVersion` | `Servicios/ServicioCotizaciones.cs`: cada `ReglaException` de NuevaVersion lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 32 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioCotizaciones · VerificarVersion y Obtener` | `Servicios/ServicioCotizaciones.cs`: cada `ReglaException` de VerificarVersion y Obtener lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 33 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioConfirmarPedido · ConfirmarAsync` | `Servicios/ServicioConfirmarPedido.cs`: cada `ReglaException` de ConfirmarAsync lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 34 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioConfirmarPedido · Cancelar` | `Servicios/ServicioConfirmarPedido.cs`: cada `ReglaException` de Cancelar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 35 | `v5.4.8 - Sprint 5 - Errores con detalle: PedidoBuilder · AgregarDetalle y Construir` | `Patrones/Comercial/PedidoBuilder.cs`: cada `ReglaException` de AgregarDetalle y Construir lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 36 | `v5.4.8 - Sprint 5 - Errores con detalle: CondicionesDespacho · Validar y Para` | `Patrones/Comercial/CondicionesDespacho.cs`: cada `ReglaException` de Validar y Para lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 37 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · Saldos y PedidoVigente` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de Saldos y PedidoVigente lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 38 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · AnularCargo` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de AnularCargo lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 39 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · ResolverEntrega` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de ResolverEntrega lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 40 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · Condicion y AutorizarDespacho` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de Condicion y AutorizarDespacho lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 41 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · Pago` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de Pago lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 42 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · AnularPago` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de AnularPago lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 43 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · Sena` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de Sena lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 44 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · AplicarSena` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de AplicarSena lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 45 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · ResolverSena` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de ResolverSena lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 46 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · CrearSeguimiento` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de CrearSeguimiento lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 47 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · RegistrarGestion` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de RegistrarGestion lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 48 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFinanzas · CerrarSeguimiento` | `Servicios/ServicioFinanzas.cs`: cada `ReglaException` de CerrarSeguimiento lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 49 | `v5.4.8 - Sprint 5 - Errores con detalle: ServicioFiscal · Registrar` | `Servicios/ServicioFiscal.cs`: cada `ReglaException` de Registrar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 50 | `v5.4.8 - Sprint 5 - Verificador: mensajes de cotizaciones, pedidos y finanzas` | En `tests/SGCP.Verificacion/ErroresYTablero.cs`: un caso por archivo del PR que comprueba `detalles[0].campo` y que el mensaje nombra el registro. Incluye la fila v5.4.8 en `README.md`. |

#### V-F · Errores con detalle: entregas, inventario, producción y reportes (API)

Repositorio **SGCPapi** · rama `sprint5/p4-errores-operacion` · versión **v5.4.9** · título del PR: `v5.4.9 - Sprint 5 - Errores con detalle: entregas, inventario, producción y reportes (API)`

**Tabla 34**

*Commits del PR V-F*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 51 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioEntregas · Transporte y EstadoTransporte` | `Servicios/ServicioEntregas.cs`: cada `ReglaException` de Transporte y EstadoTransporte lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 52 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioEntregas · Responsable y CrearRuta` | `Servicios/ServicioEntregas.cs`: cada `ReglaException` de Responsable y CrearRuta lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 53 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioEntregas · Preparar` | `Servicios/ServicioEntregas.cs`: cada `ReglaException` de Preparar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 54 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioEntregas · ValidarRuta y ReservasCompletas` | `Servicios/ServicioEntregas.cs`: cada `ReglaException` de ValidarRuta y ReservasCompletas lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 55 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioEntregas · Despachar` | `Servicios/ServicioEntregas.cs`: cada `ReglaException` de Despachar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 56 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioEntregas · Reasignar` | `Servicios/ServicioEntregas.cs`: cada `ReglaException` de Reasignar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 57 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioEntregas · Obtener y VerAsignacion` | `Servicios/ServicioEntregas.cs`: cada `ReglaException` de Obtener y VerAsignacion lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 58 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioEntregas · Sincronizar` | `Servicios/ServicioEntregas.cs`: cada `ReglaException` de Sincronizar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 59 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioEntregas · PesoIgualAlDespachado` | `Servicios/ServicioEntregas.cs`: cada `ReglaException` de PesoIgualAlDespachado lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 60 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioEntregas · Revisar` | `Servicios/ServicioEntregas.cs`: cada `ReglaException` de Revisar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 61 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioEntregas · FinalizarRuta` | `Servicios/ServicioEntregas.cs`: cada `ReglaException` de FinalizarRuta lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 62 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioInventario · LoteApto y BloquearLote` | `Servicios/ServicioInventario.cs`: cada `ReglaException` de LoteApto y BloquearLote lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 63 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioInventario · LoteExterno` | `Servicios/ServicioInventario.cs`: cada `ReglaException` de LoteExterno lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 64 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioInventario · AnularEntrada` | `Servicios/ServicioInventario.cs`: cada `ReglaException` de AnularEntrada lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 65 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioInventario · Reservar` | `Servicios/ServicioInventario.cs`: cada `ReglaException` de Reservar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 66 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioInventario · Liberar` | `Servicios/ServicioInventario.cs`: cada `ReglaException` de Liberar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 67 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioInventario · ResolverIncidencia` | `Servicios/ServicioInventario.cs`: cada `ReglaException` de ResolverIncidencia lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 68 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioProduccion · Animal y CambiarEstadoAnimal` | `Servicios/ServicioProduccion.cs`: cada `ReglaException` de Animal y CambiarEstadoAnimal lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 69 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioProduccion · Sanidad y AnimalApto` | `Servicios/ServicioProduccion.cs`: cada `ReglaException` de Sanidad y AnimalApto lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 70 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioProduccion · Iniciar` | `Servicios/ServicioProduccion.cs`: cada `ReglaException` de Iniciar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 71 | `v5.4.9 - Sprint 5 - Errores con detalle: ServicioProduccion · Anular y Orden` | `Servicios/ServicioProduccion.cs`: cada `ReglaException` de Anular y Orden lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 72 | `v5.4.9 - Sprint 5 - Errores con detalle: ReportesFacade · Consultar` | `Patrones/Reportes/ReportesFacade.cs`: cada `ReglaException` de Consultar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 73 | `v5.4.9 - Sprint 5 - Errores con detalle: ReportesController · Exportar, Constancia, ConstanciaPorPedido, Emitir y Consultar` | `Controllers/ReportesController.cs`: cada `ReglaException` de Exportar, Constancia, ConstanciaPorPedido, Emitir y Consultar lleva `DetalleError` con el campo, y el mensaje dice el registro (código o nombre) y qué hacer. |
| 74 | `v5.4.9 - Sprint 5 - Verificador: mensajes de entregas, inventario, producción y reportes` | En `tests/SGCP.Verificacion/ErroresYTablero.cs`: un caso por archivo del PR que comprueba `detalles[0].campo` y que el mensaje nombra el registro. Incluye la fila v5.4.9 en `README.md`. |

#### V-G · Tablero comercial (API)

Repositorio **SGCPapi** · rama `sprint5/p4-tablero-api` · versión **v5.4.10** · título del PR: `v5.4.10 - Sprint 5 - Tablero comercial (API)`

**Tabla 35**

*Commits del PR V-G*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 75 | `v5.4.10 - Sprint 5 - Tablero: días en hora de Bolivia` | `Comun/HoraBolivia.cs`: convierte un día local (UTC-4, sin horario de verano) en su rango UTC `[00:00, 24:00)`. Reemplaza los `AddHours(-4)` sueltos solo donde los usa el tablero. |
| 76 | `v5.4.10 - Sprint 5 - Tablero: endpoint y tarjeta de lo cobrado` | `Controllers/TableroController.cs`, GET `api/v1/tablero?desde=AAAA-MM-DD&hasta=AAAA-MM-DD` (por defecto: los últimos 30 días hasta hoy). **Cobrado** = pagos no anulados del día, incluidas las señas, agrupados por medio (Efectivo, QR, Transferencia y Otro: `Pago.Medio` es texto libre). |
| 77 | `v5.4.10 - Sprint 5 - Tablero: lo vendido, en el local o a domicilio` | **Vendido** = cargos no anulados de pedidos no cancelados con fecha del día. Se separa por `Entrega.Modalidad` (RETIRO_LOCAL o DOMICILIO), más «sin entrega» si todavía no tiene. |
| 78 | `v5.4.10 - Sprint 5 - Tablero: por cobrar y vencido` | Reutiliza `ServicioFinanzas.Saldos` (línea 19). **Por cobrar** = suma de saldos; **vencido** = saldo de pedidos con `CondicionPago.Vencimiento` anterior a hoy, con los días de atraso. |
| 79 | `v5.4.10 - Sprint 5 - Tablero: señas del día` | Importe y cantidad de las señas de hoy, y cuántas siguen sin resolver (`Sena.ResueltaEn == null`). Las señas ya están dentro de Cobrado: se muestran aparte solo como detalle. |
| 80 | `v5.4.10 - Sprint 5 - Tablero: operación del día` | Pedidos con `FechaComprometida` hoy y cuántos siguen sin preparar; entregas PREPARADA o DESPACHADA; entregas OBSERVADA; lotes BLOQUEADO; kg disponibles y lotes. |
| 81 | `v5.4.10 - Sprint 5 - Tablero: serie diaria de cobrado y vendido` | Un punto por día del rango, con cero en los días sin movimiento. |
| 82 | `v5.4.10 - Sprint 5 - Tablero: pedidos por estado` | Estado operativo de cada pedido: CANCELADO si el comercial está cancelado; ENTREGADO o DESPACHADO según su entrega; EN_PREPARACION si la preparación es PROGRAMADA, EN_PREPARACION o PREPARADO; y CONFIRMADO en los demás casos. |
| 83 | `v5.4.10 - Sprint 5 - Tablero: los cinco clientes con mayor saldo` | Nombre, saldo y días de atraso. |
| 84 | `v5.4.10 - Sprint 5 - Tablero: entregas de hoy por repartidor` | Entregadas, pendientes y observadas por responsable. |
| 85 | `v5.4.10 - Sprint 5 - Tablero: alertas de inventario y frío` | Lote vencido con stock; lote que vence en 3 días o menos; cámara con la última lectura fuera de rango (`FueraDeRango`, de S-E); cámara ocupada al 90 % o más. Si las cámaras de Sebastián aún no están en `main`, este commit espera. |
| 86 | `v5.4.10 - Sprint 5 - Tablero: cada bloque según los permisos de quien entra` | Cobrado, señas y por cobrar con `saldos.consultar`; vendido y pedidos con `pedidos.consultar`; entregas con `entregas.administrar`; inventario y alertas con `inventario.consultar`. Sin permiso, el bloque es `null`. COMPRADOR recibe 403. |
| 87 | `v5.4.10 - Sprint 5 - Verificador: cifras del tablero con datos conocidos` | En `ErroresYTablero.cs`: un pago de Bs 100 en efectivo, una seña de Bs 50 por QR y un cargo de Bs 200 dan cobrado 150, vendido 200 y por cobrar 200 − lo aplicado. Un pago a las 23:30 de Bolivia cuenta para ese día y no para el siguiente. Incluye la fila v5.4.10 en `README.md`. |

#### V-H · Tablero comercial (web)

Repositorio **SGCPuiweb** · rama `sprint5/p4-tablero-web` · versión **v5.4.4** · título del PR: `v5.4.4 - Sprint 5 - Tablero comercial (web)`

**Tabla 36**

*Commits del PR V-H*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 88 | `v5.4.4 - Sprint 5 - Tablero: Chart.js dentro del proyecto` | `wwwroot/lib/chartjs/` con `chart.umd.min.js` de la versión 4 y su `LICENSE`. Sin CDN: la web también se usa en una red local sin internet. |
| 89 | `v5.4.4 - Sprint 5 - Tablero: cliente de la API y DTO` | `TableroDto` en `Models/Dtos` y el método en el cliente de la API. |
| 90 | `v5.4.4 - Sprint 5 - Tablero: tarjetas principales` | `Views/Inicio/Index.cshtml`: Cobrado, Vendido, Por cobrar y Señas, como en la figura 1. |
| 91 | `v5.4.4 - Sprint 5 - Tablero: indicadores del día` | Pedidos para hoy, entregas pendientes, entregas observadas, lotes bloqueados y stock disponible. |
| 92 | `v5.4.4 - Sprint 5 - Tablero: gráfico de cobrado y vendido` | Barras de cobrado y línea de vendido, con el día de hoy resaltado. |
| 93 | `v5.4.4 - Sprint 5 - Tablero: dona de pedidos por estado` | Con el total al centro y la leyenda con las cantidades. |
| 94 | `v5.4.4 - Sprint 5 - Tablero: clientes con mayor saldo` | Tabla con la etiqueta de atraso y enlace a Cobranza. |
| 95 | `v5.4.4 - Sprint 5 - Tablero: entregas por repartidor` | Barras apiladas: entregada, pendiente y observada. |
| 96 | `v5.4.4 - Sprint 5 - Tablero: alertas` | Lista con color según gravedad. |
| 97 | `v5.4.4 - Sprint 5 - Tablero: filtro desde y hasta` | Formulario GET; las fechas se muestran y se envían como días de Bolivia. |
| 98 | `v5.4.4 - Sprint 5 - Tablero: el comprador sigue viendo su resumen` | Para COMPRADOR, la pantalla de inicio actual queda igual. |
| 99 | `v5.4.4 - Sprint 5 - Tablero: diseño en celular` | En pantallas angostas las tarjetas pasan a una columna y los gráficos ocupan todo el ancho. Incluye la fila v5.4.4 en `README.md`. |

#### V-I · Tablero y mensajes de error (documentación)

Repositorio **SGCPdocumentacion** · rama `sprint5/p4-documentacion-tablero` · versión **v5.4.0** · título del PR: `v5.4.0 - Sprint 5 - Tablero y mensajes de error (documentación)`

**Tabla 37**

*Commits del PR V-I*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 100 | `v5.4.0 - Sprint 5 - Guía del tablero: qué significa cada cifra` | `00_Definicion/Tablero_comercial.md`: Cobrado, Vendido, Por cobrar, Señas, el día en hora de Bolivia y qué perfil ve cada bloque. |
| 101 | `v5.4.0 - Sprint 5 - Evidencias de prueba en la web de errores y tablero` | `00_Definicion/Evidencias_Pendientes_Sprint5/Victor/` con un `LEEME.md`. Incluye la fila v5.4.0 en `README.md`. |

## 6. Comprobación automática del avance

`SGCPdocumentacion/99_Herramientas/pendientes_sgcp/comprobar.py` revisa los cuatro repositorios sin modificar nada: trae `origin/main`, cuenta los commits de cada integrante con la misma regla del Excel (sin commits de fusión) y busca en el código las marcas de cada PR (archivos, rutas y códigos de error de este documento). También avisa si encuentra commits con `Co-Authored-By` o PR fusionados con squash.

```
cd Modelado_Chancheria   # la carpeta que tiene los cuatro repositorios
python3 SGCPdocumentacion/99_Herramientas/pendientes_sgcp/comprobar.py --persona todos
python3 SGCPdocumentacion/99_Herramientas/pendientes_sgcp/comprobar.py --persona sofia --compilar
```

Con `--compilar` además corre los comandos de 2.6 sobre una copia limpia de `origin/main`, así se ve si lo fusionado compila y pasa las pruebas, sin tocar la carpeta de trabajo de nadie.

## 7. Cómo se cierra

El domingo 13 a las 23:59 tiene que cumplirse todo esto:

1. Los 28 PR de las secciones 3 a 5 están fusionados en `main` con merge commit.
2. `comprobar.py --persona todos --compilar` muestra cada PR como hecho, la compilación sin errores, los verificadores sin «FALLÓ» y cada integrante con 118 commits o más.
3. Cada PR tiene sus capturas de la web y la revisión de otro integrante.
4. Las carpetas `00_Definicion/Evidencias_Pendientes_Sprint5/<nombre>/` tienen las capturas con su `LEEME.md`.
5. Nadie fusionó con squash ni dejó líneas `Co-Authored-By`.

Si algo de este documento no coincide con el código, o una regla de la tabla 6 no se puede cumplir, se avisa en el grupo con la línea exacta **antes** de inventar otra solución.
