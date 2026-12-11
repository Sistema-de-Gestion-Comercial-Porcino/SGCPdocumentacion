"""Genera el enunciado de los pendientes del SGCP (revisión del 11 dic 2026) en Markdown.

Uso: python3 enunciado.py <salida.md>
El mismo Markdown lo convierte md_a_docx.py en el Word que se entrega.
"""
import sys
from commits import PERSONAS, REGISTROS, total

ACTUAL = {"sebastian": 18, "sofia": 10, "victor": 17}
DARIO, META = 117, 118  # Dario tiene 117 en main; el commit de este enunciado lo deja en 118
SECCION = {"sebastian": 3, "sofia": 4, "victor": 5}

tablas = [0]
def tabla(titulo, cabecera, filas):
    tablas[0] += 1
    out = [f"**Tabla {tablas[0]}**", "", f"*{titulo}*", "", "| " + " | ".join(cabecera) + " |", "|" + "---|" * len(cabecera)]
    out += ["| " + " | ".join(str(c).replace("|", "\\|") for c in f) + " |" for f in filas]
    return "\n".join(out) + "\n"

def commits_de(clave):
    nombre, corto, prs = next((n, c, p) for k, n, c, p in PERSONAS if k == clave)
    md, n = [], 0
    for pr in prs:
        md.append(f"#### {pr['clave']} · {pr['titulo']}\n")
        md.append(f"Repositorio **{pr['repo']}** · rama `{pr['rama']}` · versión **{pr['version']}** · título del PR: "
                  f"`{pr['version']} - Sprint 5 - {pr['titulo']}`\n")
        filas = []
        for msg, detalle in pr["commits"]:
            n += 1
            filas.append((n, f"`{pr['version']} - Sprint 5 - {msg}`", detalle))
        md.append(tabla(f"Commits del PR {pr['clave']}", ["N.º", "Mensaje del commit", "Qué cambia"], filas))
    return "\n".join(md)

def resumen_prs(clave):
    _, _, prs = next((n, c, p) for k, n, c, p in PERSONAS if k == clave)
    return tabla("PR en el orden en que se abren",
                 ["PR", "Repositorio", "Versión", "Commits", "Contenido"],
                 [(p["clave"], p["repo"], p["version"], len(p["commits"]), p["titulo"]) for p in prs])

R = {
    "maestros": [
        ("clasificación", "No tiene productos", "Todos sus productos ya están eliminados", "Tiene productos vigentes: `CLASIFICACION_CON_PRODUCTOS`, con sus nombres"),
        ("producto", "Sin precios, detalles, lotes, existencias, previsiones ni resultados", "Tiene historial", "Tiene existencia física o pedidos abiertos: `PRODUCTO_CON_EXISTENCIA` / `PRODUCTO_CON_PEDIDOS`"),
        ("precio", "La vigencia todavía no empezó", "La vigencia ya rigió", "Es la única vigencia actual del producto: `PRECIO_VIGENTE_UNICO`"),
        ("cliente", "Sin cotizaciones, pedidos, pagos ni cuenta (como hoy)", "Tiene historial; su cuenta de comprador se desactiva", "Tiene pedidos abiertos o saldo: reutiliza `VerificarDependenciasAsync`"),
        ("usuario", "Nunca inició sesión ni es responsable de nada", "Tiene historial; se cierran sus sesiones", "Es tu propia cuenta o el último superadministrador activo"),
        ("transporte", "No tiene rutas", "Tiene rutas", "Está en una ruta EN_REPARTO"),
        ("ruta", "No tiene entregas", "Tiene entregas", "Está EN_REPARTO"),
        ("animal", "Sin controles sanitarios ni órdenes", "Tiene historial", "Tiene una orden PLANIFICADA o EN_PROCESO"),
        ("control sanitario", "Es el último del animal y el animal no fue faenado; el animal vuelve al estado del control anterior", "—", "No es el último, o el animal ya tiene orden: `CONTROL_SANITARIO_CON_HISTORIAL`"),
    ],
    "operacion": [
        ("orden de producción", "PLANIFICADA o ANULADA sin consumos ni resultados (se borran sus previsiones)", "CONFIRMADA o ANULADA con historial", "EN_PROCESO: `ORDEN_EN_PROCESO`"),
        ("lote", "Sin pesaje, existencias ni movimientos", "Su existencia está en cero y no tiene reservas activas", "Tiene stock: `LOTE_CON_STOCK`, con los kg"),
        ("pesaje", "Sin entrada de inventario (el lote se puede volver a pesar)", "Su entrada fue anulada", "Su entrada está vigente: anularla primero"),
        ("entrada de inventario", "—", "Anulada; si está vigente, se anula con el mismo motivo (reglas de `AnularEntrada`) y se marca", "Lo que hoy impide anularla"),
        ("reserva", "—", "LIBERADA; si está activa, se libera con el motivo y se marca", "Ya se despachó"),
        ("control de frío", "ACEPTADO, sin bloqueos", "RECHAZADO que bloqueó lotes (los lotes siguen bloqueados)", "—"),
        ("incidencia", "—", "Resuelta", "Abierta: `INCIDENCIA_ABIERTA` (resolverla primero)"),
    ],
    "comercial": [
        ("cotización", "BORRADOR o solicitud sin versiones ni pedido", "Rechazada, vencida o aceptada sin pedido vigente", "Tiene un pedido vigente"),
        ("pedido", "—", "CANCELADO o CERRADO", "Abierto: cancelarlo primero, con motivo"),
        ("cargo", "—", "Anulado; si está vigente y sin pagos, se anula y se marca", "Tiene pagos aplicados: `CARGO_CON_PAGOS`"),
        ("pago", "Sin aplicaciones ni seña", "Anulado; si está vigente, se anula con el motivo (reglas de `AnularPago`) y se marca", "Lo que hoy impide anularlo"),
        ("seña", "—", "Resuelta", "Sin resolver: `SENA_SIN_RESOLVER`"),
        ("seguimiento de cobro", "Sin gestiones", "Cerrado", "Abierto con gestiones"),
        ("entrega", "PREPARADA (el pedido vuelve a quedar sin entrega)", "ENTREGADA, CANCELADA u OBSERVADA ya resuelta", "DESPACHADA en curso: `ENTREGA_EN_CURSO`"),
    ],
}

def documento():
    md = []
    a = md.append
    a("# Enunciado de pendientes del SGCP: revisión del 11 de diciembre de 2026\n")
    a("Sistema de Gestión Comercial Porcino (SGCP) · CRM de ventas para una chanchería de Santa Cruz de la Sierra\n")
    a("## 1. Para qué es este documento\n")
    a("Para: **Angel Sebastian Eguez Mur**, **Sofia Cuellar Roca** y **Victor Manuel Manrique Arancivia**. "
      "Fecha límite: **domingo 13 de diciembre de 2026 a las 23:59, hora de Bolivia**, con todo fusionado en `main`.\n")
    a("El 11 de diciembre se revisó el SGCP desde la web y quedaron seis pendientes. Este documento los reparte entre "
      "Sebastián, Sofía y Victor, con cada commit ya definido: qué archivo cambia, con qué mensaje y cómo se comprueba. "
      "Dario no tiene tareas en esta ronda: ya hizo la mayor parte de los commits del proyecto.\n")
    a(tabla("Los seis pendientes y quién los resuelve", ["N.º", "Pendiente", "Responsable", "Sección"], [
        (1, "El pesaje de un lote por unidad pide peso bruto y tara (una cabeza de 5,5 − 0,5 quedó como «5 unidades»)", "Sebastián", "3.1"),
        (2, "No hay cámaras ni lugares de almacén administrados en un solo lugar; las listas largas no tienen buscador", "Sebastián", "3.3 y 3.4"),
        (3, "Los errores no dicen dónde está el problema («producto sin familia», «no está activo», «unidad no compatible»)", "Victor", "5.2"),
        (4, "En una orden de faeneo aparecen insumos y el error no dice qué producto falla", "Sebastián", "3.2"),
        (5, "No se puede eliminar casi nada, ni siquiera como superadministrador (se perdieron 10 puntos en Web III)", "Sofía", "4"),
        (6, "No hay un tablero comercial que muestre cuánto se cobró y se vendió por día", "Victor", "5.3"),
    ]))
    a("La meta es que, con estos commits, cada uno llegue a la misma cantidad de commits que Dario en el Excel de gestión "
      f"(`02_Ingenieria_de_Software/Tareas_finales/Gestion_Sprints_SGCP.xlsx`, hoja «5 Control», regenerada el 11 de diciembre). "
      f"Dario tiene {DARIO} commits en `main` y el commit de este enunciado lo lleva a {META}.\n")
    a(tabla("Commits en main y meta de cada integrante", ["Integrante", "Commits hoy", "Commits de este enunciado", "Total al terminar"], [
        (n, ACTUAL[k], total(p), ACTUAL[k] + total(p)) for k, n, c, p in PERSONAS] + [("Dario Haziel Tambo Parra", DARIO + 1, 0, META)]))
    a("Los commits son pequeños a propósito, pero **cada uno es un cambio real que compila, pasa las pruebas y se puede "
      "mostrar**. Un commit que no cambia nada, o que junta dos filas de la tabla, no cumple este enunciado.\n")

    a("## 2. Reglas para los tres\n")
    a("### 2.1 Orden del trabajo por turnos\n")
    a("Para que no haya choques de código, el trabajo va en **siete turnos**. En cada turno los tres trabajan a la vez, pero "
      "cada uno en archivos que los otros dos no tocan en ese turno. Los PR de un turno se fusionan **en el orden de la tabla** "
      "y el turno siguiente empieza recién cuando están todos en `main`. Antes de abrir cada PR, y otra vez antes de "
      "fusionarlo, se hace `git pull origin main` en la rama.\n")
    a(tabla("Orden de trabajo por turnos", ["Turno", "Victor", "Sofía", "Sebastián", "Orden de fusión"], [
        ("0 · viernes 11, noche", "V-A: paquete vulnerable (1 commit)", "—", "—", "V-A. Nadie fusiona nada antes"),
        ("1 · sábado 12, hasta las 12:00", "V-B: base de errores (API)", "F-A: base de eliminación y su migración (API)", "S-G: buscador en las listas (web)", "V-B → F-A → S-G"),
        ("2 · sábado 12, de 12:00 a 18:00", "V-E: mensajes de cotizaciones, pedidos y finanzas (API)", "F-B: base web de eliminación; F-C: eliminar datos maestros (API)", "S-A y S-C: pesaje y orden de producción (API); S-B y S-D: lo mismo en la web", "F-B → S-A → S-C → V-E → F-C → S-B → S-D"),
        ("3 · sábado 12, noche", "V-C: errores en la web; V-D: mensajes de acceso, catálogo, clientes, usuarios y precios (API)", "F-D: eliminar maestros (web); F-G: eliminar comerciales (API)", "S-E: cámaras y su migración (API)", "S-E → V-C → V-D → F-D → F-G"),
        ("4 · domingo 13, hasta las 13:00", "V-G: tablero (API); V-H: tablero (web)", "F-H: eliminar comerciales (web); F-E: eliminar registros de operación (API)", "S-F: cámaras (web)", "S-F → F-H → V-G → V-H → F-E"),
        ("5 · domingo 13, de 13:00 a 19:00", "V-F: mensajes de entregas, inventario, producción y reportes (API)", "F-F: eliminar operación (web); F-I y F-J: papelera", "Revisa los PR de Sofía y Victor", "F-F → V-F → F-I → F-J"),
        ("6 · domingo 13, hasta las 23:59", "V-I: documentación y evidencias", "F-K: documentación y evidencias", "S-H: documentación y evidencias", "S-H → F-K → V-I; luego `comprobar.py --persona todos --compilar`"),
    ]))
    a("Por qué este orden:\n")
    a("- **V-A va solo y primero**, porque mientras no esté en `main` ningún PR de la API pasa la CI (`--warnaserror` falla con NU1903).")
    a("- **Las migraciones nunca van a la vez:** la de Sofía (F-A) en el turno 1 y la de Sebastián (S-E) en el turno 3. Dos "
      "migraciones en paralelo chocan en `SgcpContextModelSnapshot.cs` y en `SgcpContextSqlServerModelSnapshot.cs`. Si igual "
      "ocurre, se borra la migración propia (`dotnet ef migrations remove`), se trae `main` y se vuelve a crear. Nunca se "
      "edita el snapshot a mano. Las cámaras además necesitan `IEliminable` de F-A.")
    a("- **Mensajes y eliminación no tocan los mismos servicios a la vez.** Victor cambia los mensajes de un grupo de servicios "
      "solo después de que Sofía agregó ahí sus métodos `Eliminar` (o antes de que empiece), nunca al mismo tiempo: comercial "
      "(V-E antes que F-G), maestros (F-C antes que V-D) y operación (S-E y F-E antes que V-F).")
    a("- **En la web pasa lo mismo:** el buscador (S-G) toca `site.js` y muchas vistas, así que va primero; los errores de la web "
      "(V-C) tocan `ClienteApiBase.cs` y `site.js`, así que van después de F-B y de S-G; las pantallas de Almacén y Frío las toca "
      "primero Sebastián (S-F) y después Sofía (F-F); y el menú (`_Layout.cshtml`), primero S-F y después F-J.")
    a("- **El commit de alertas del tablero** usa `FueraDeRango` de las cámaras, por eso V-G va en el turno 4, después de S-E.\n")
    a("Reglas de los turnos:\n")
    a("- Quien termina antes **no adelanta trabajo del turno siguiente**: revisa y prueba en la web los PR de los otros dos (2.3).")
    a("- Sofía y Sebastián tocan `ServicioProduccion.cs` en el turno 2 (ella agrega `Eliminar` de animal y de control "
      "sanitario; él cambia `Crear`, `Consumir` y `Confirmar`). Para que Git los junte sin conflicto, los métodos `Eliminar` "
      "se agregan **al final de la clase** y S-C se fusiona antes que F-C. Esa misma regla vale para todos los `Eliminar`.")
    a("- Cada PR agrega su fila al historial de versiones del `README.md`, y por eso el README casi siempre choca. Se resuelve "
      "conservando las dos filas, en orden de versión.")
    a("- Si un PR se atrasa, los que dependen de él esperan. Se avisa en el grupo con el PR y el motivo; no se reordena "
      "por cuenta propia.\n")
    a("### 2.2 Ramas, commits y versiones\n")
    a("- Una rama por PR, con el nombre de la tabla del PR (`sprint5/p2-…` Sebastián, `sprint5/p3-…` Sofía, `sprint5/p4-…` Victor), "
      "creada desde `main` actualizado.")
    a("- El mensaje de cada commit es **exactamente** el de la tabla, con el prefijo de versión del PR: "
      "`v5.2.0 - Sprint 5 - Pesaje: …`. Todos los commits de un PR llevan la misma versión. Es la convención de los README: "
      "MAYOR es el sprint (5) y MENOR es la parte de cada uno (2 Sebastián, 3 Sofía, 4 Victor).")
    a("- Se firma con el nombre de git de siempre, porque es el que reconoce el Excel "
      "(`99_Herramientas/integrador_20261129/datos_sprints.py`, línea 12): **sebaxtianmur89** (o «Candombe .»), "
      "**Sofia Cuellar Roca** y **VictorManrique01**. Con otro nombre, los commits no se cuentan. Comprobar con `git config user.name`.")
    a("- Ningún commit ni PR lleva líneas `Co-Authored-By`, «Generated with…» ni menciones a una IA.")
    a("- Cada commit compila y pasa los verificadores (2.6) **por sí solo**. Nada de «arreglo en el siguiente commit».")
    a("- La fila del historial de versiones del `README.md` del repositorio va dentro del último commit de cada PR, con el "
      "formato `| v5.2.0 | 2026-12-12 | 5 | Qué cambia | Tu nombre completo |`.\n")

    a("### 2.3 Pull requests\n")
    a("- Título: `<versión> - Sprint 5 - <título del PR>` (está en cada tabla).")
    a("- Descripción: qué cambia, la lista de commits, **la salida de los comandos de 2.6 pegada** y **las capturas de la web** de 2.7.")
    a("- Lo revisa **otro de los tres** (no el autor), que también levanta la web y repite la prueba. Eso además sube la revisión "
      "cruzada del Excel.")
    a("- Se fusiona con **«Create a merge commit»**. **Nunca «Squash and merge» ni «Rebase and merge»**: el squash junta todos "
      "los commits del PR en uno solo y el Excel cuenta uno. Si el repositorio no ofrece el merge commit, avisar antes de fusionar.")
    a("- Después de fusionar: borrar la rama y hacer `git checkout main && git pull`.\n")

    a("### 2.4 Contratos compartidos\n")
    a("Son las tres decisiones que usan los tres. Están tomadas: no se cambian sin hablarlo con el equipo.\n")
    a("**Errores con detalle (lo construye Victor en V-B; los demás ya lo usan en su código nuevo).** La respuesta de error "
      "sigue siendo `{codigo, mensaje, detalles}` (`Contratos/Respuestas/Respuestas.cs:3`). Cada elemento de `detalles` es "
      "`{campo, valor, motivo}`. El `mensaje` siempre dice **qué registro** (código o nombre), **qué está mal** y **qué hacer**. "
      "Ejemplo: `{\"codigo\":\"CAMARA_SIN_ESPACIO\",\"mensaje\":\"“Cámara 2” tiene 80 kg libres y la entrada es de 120 kg. "
      "Elige otra cámara o libera espacio.\",\"detalles\":[{\"campo\":\"camaraId\",\"valor\":\"CAM-002\",\"motivo\":\"Sin espacio\"}]}`. "
      "Si V-B todavía no está en `main`, se pasa igual un objeto anónimo con esas tres propiedades: la API ya lo acepta "
      "(`Comun/ReglaException.cs:3`).\n")
    a("**Eliminación (la construye Sofía en F-A; Sebastián la usa en las cámaras).** `DELETE api/v1/<recurso>/{id}?motivo=…` "
      "con el permiso `registros.eliminar` (solo SUPERADMIN y PROPIETARIO). Si el registro no tiene nada vinculado, se borra "
      "físicamente; si tiene historial, se marca como eliminado (`EliminadoEn`) y desaparece de los listados. Responde "
      "`{modo: \"FISICO\"|\"LOGICO\", vinculos: [...]}`. Todo queda en la auditoría con el motivo.\n")
    a("**El día es el de Bolivia.** La base guarda UTC. «Hoy», «del día» y los filtros por fecha se calculan en UTC−4 "
      "(Bolivia no tiene horario de verano). Un pago a las 23:30 del viernes es del viernes, aunque en UTC ya sea sábado.\n")

    a("### 2.5 Levantar el sistema y los usuarios de prueba\n")
    a("Se sigue `SGCPdocumentacion/00_Definicion/Como_ejecutar_el_sistema.md`: MySQL local, `dotnet user-secrets` y "
      "`dotnet run --project src/SGCP.Api` (puerto 5081, Swagger en `/swagger`), y en otra terminal "
      "`dotnet run --project src/SGCP.Web` (puerto 5080). La primera vez solo existe `admin`. Con `admin`, desde "
      "Usuarios, se crea una cuenta por perfil para probar los permisos: `prueba.propietario`, `prueba.administrador`, "
      "`prueba.ventas`, `prueba.finanzas`, `prueba.produccion`, `prueba.almacen` y `prueba.entrega`, con la clave que cada uno "
      "elija. Las claves no se suben al repositorio ni se pegan en los PR.\n")

    a("### 2.6 Comprobación con comandos (antes de cada commit)\n")
    a("```")
    a("cd SGCPapi")
    a("dotnet build SGCPapi.sln --configuration Release --warnaserror")
    a("dotnet run --project tests/SGCP.Verificacion --configuration Release -- --s234-sqlite")
    a("dotnet tool restore")
    a("dotnet ef migrations has-pending-model-changes --project src/SGCP.Api --context SgcpContext")
    a("dotnet ef migrations has-pending-model-changes --project src/SGCP.Api --context SgcpContextSqlServer")
    a("")
    a("cd ../SGCPuiweb")
    a("dotnet build SGCPuiweb.sln --configuration Release --warnaserror")
    a("dotnet run --project tests/SGCP.Web.Verificacion --configuration Release")
    a("```\n")
    a("Lo esperado: la compilación termina con «0 Errores» (o «0 Error(s)»); el verificador de la API imprime líneas «OK …» "
      "y termina con «RESULTADO Clientes REST: … comprobaciones correctas», **sin ninguna línea «FALLÓ»**; las dos "
      "comprobaciones de migraciones dicen «No changes have been made to the model since the last migration.»; y el "
      "verificador web termina con «RESULTADO WEB: … comprobaciones de compatibilidad correctas». El 11 de diciembre, sobre "
      "`main`, el verificador de la API pasó 285 comprobaciones con SQLite y el de la web 46. El número solo puede subir.\n")
    a("Las pruebas nuevas van en un archivo por persona dentro de `tests/SGCP.Verificacion/` (`PendientesSebastian.cs`, "
      "`Eliminacion.cs` y `ErroresYTablero.cs`), con el mismo estilo de `ClientesRest.cs`: una clase estática con "
      "`Ejecutar(HttpClient http)` y una línea «OK …» por comprobación. Se llaman desde `Program.cs` justo después de "
      "`await SolicitudComprador.Ejecutar(http);` (línea 303), para que corran siempre, también sin MySQL. Cada módulo inicia "
      "sesión por su cuenta como `admin` con la clave de prueba `Prueba-local-2026!` (la fija `Program.cs:41` solo para la base "
      "temporal; así lo hace `SolicitudComprador.cs:35`), guarda el encabezado `Authorization` que encontró y lo deja igual al "
      "terminar, para no romper los módulos que corren después. La base de prueba ya trae el catálogo de ejemplo.\n")

    a("### 2.7 Probar en la web (obligatorio)\n")
    a("Que pasen los comandos **no alcanza**. Cada PR se prueba en la web, con la API y la web levantadas (2.5), siguiendo "
      "el bloque «Probar en la web» de su sección. Para cada prueba se guarda una captura de la pantalla con el resultado "
      "y se adjunta al PR. Un PR sin capturas no se aprueba. En cada prueba hay que mirar tres cosas:\n")
    a("1. El camino correcto funciona y el resultado se ve en la pantalla (no solo en Swagger).")
    a("2. El camino que debe fallar muestra el mensaje **junto al campo** y dice qué registro y qué hacer.")
    a("3. Un perfil sin permiso no ve el botón y, si entra por la dirección, llega a «Sin permiso».\n")

    a("### 2.8 Texto para la IA de cada uno\n")
    a("Si se trabaja con una IA, se le pega este texto (cambiando el nombre y la sección) antes de empezar:\n")
    a("```")
    a("Soy <nombre>. Trabajo en el SGCP (cuatro repositorios: SGCPapi, SGCPuiweb, SGCPuimovil, SGCPdocumentacion).")
    a("Lee completo SGCPdocumentacion/Reparto_del_SGCP/fuentes/Enunciado_Pendientes_SGCP.md.")
    a("Haz solo la sección <3, 4 o 5>, en el turno que indica la tabla de 2.1; nunca adelantes un PR de otro turno.")
    a("Dentro de cada PR, ve commit por commit en el orden de su tabla, después de git pull origin main.")
    a("Para cada commit: haz solo lo que dice su fila; corre los comandos de 2.6 y no sigas si algo falla;")
    a("haz el commit con el mensaje exacto de la tabla, con mi usuario de git, sin Co-Authored-By ni menciones a una IA.")
    a("Al terminar cada PR: levanta la API y la web, sigue «Probar en la web» de mi sección, guía las capturas")
    a("y corre: python3 SGCPdocumentacion/99_Herramientas/pendientes_sgcp/comprobar.py --persona <sebastian|sofia|victor>")
    a("Muéstrame la salida antes de abrir el PR. Si algo del documento no coincide con el código, no inventes:")
    a("detente y dime qué línea no coincide.")
    a("```\n")

    # ------------------------------------------------------------ Sebastián
    a("## 3. Sebastián: pesaje, orden de producción, cámaras y buscador\n")
    a(resumen_prs("sebastian"))
    a("### 3.1 Pesaje de un lote por unidad\n")
    a("**Qué pasa.** `ServicioInventario.Pesar` (línea 69) siempre calcula `Neto = PesoBruto − Tara` (línea 85), aunque el "
      "lote sea por `unidad`. En la revisión, una cabeza de cerdo pesada con bruto 5,5 y tara 0,5 quedó como «5 unidades "
      "disponibles». La unidad de cada producto es `kg`, `g` o `unidad` (`Contratos/Peticiones/Peticiones.cs:36`) y el lote "
      "la copia del producto.\n")
    a("**Qué se espera.** Si el lote es por unidad, la pantalla pide una **cantidad entera** y no pide bruto ni tara. Si es "
      "en kg o g, todo sigue igual. La API hace cumplir las dos reglas aunque alguien llame sin la web.\n")
    a("**Probar en la web** (perfil `prueba.almacen`):\n")
    a("1. Productos (con `admin`): crear «Cabeza de cerdo», unidad «Unidad». Almacén → Recibir lote externo de ese producto.")
    a("2. Almacén → Pesar: al elegir el lote, desaparecen bruto y tara y aparece «Cantidad». Escribir 5,5: el error sale junto al campo. Escribir 5 y guardar.")
    a("3. Confirmar la entrada: Existencias muestra **5 unidades**, no 5,000 kg. En Pesajes, bruto y tara muestran «—».")
    a("4. Repetir con un lote en kg (bruto 12,5 y tara 0,5): el neto es 12 kg, como antes.\n")
    a("### 3.2 Orden de producción: productos según el tipo\n")
    a("**Qué pasa.** La web carga todos los productos activos para cualquier orden (`Controllers/ProduccionController.cs:186`), "
      "así que en una orden de faeneo aparecen insumos y derivados. La API sí los rechaza, pero con un único mensaje para cinco "
      "causas distintas: «La previsión requiere producto activo, familia y unidad compatibles.» "
      "(`ServicioProduccion.cs:117`), sin decir cuál producto ni cuál causa.\n")
    a("**Qué se espera.** Faeneo muestra solo carne fresca y fabricación solo derivados. Cada error dice el producto y la causa.\n")
    a("**Probar en la web** (perfil `prueba.produccion`): Producción → Nueva orden. Con «Faeneo» la lista de productos solo "
      "trae carne fresca; al cambiar a «Fabricación» solo derivados, y la previsión que ya no corresponde se quita con un "
      "aviso. Con `admin`, desactivar «Costilla» y, en otra pestaña, enviar la orden que la usaba: el error dice «El producto "
      "“Costilla” está inactivo…» junto a esa fila.\n")
    a("### 3.3 Cámaras y lugares de almacén\n")
    a("**Qué pasa.** La ubicación es texto libre en dos lugares sin relación: `Existencia.Ubicacion` (la escribe la entrada "
      "física, `Views/Almacen/Entrada.cshtml:15`) y `ControlFrio.Ubicacion`. La lista de «cámaras» del formulario de frío se "
      "arma juntando esos textos (`Controllers/FrioController.cs:80`), así que «Cámara 1» y «camara 1 » cuentan como dos "
      "cámaras, y el bloqueo por falla de frío compara textos (`ServicioInventario.cs:323`). No se sabe cuánto espacio queda.\n")
    a("**Qué se espera.** Una pantalla para administrar cámaras con capacidad y rango de temperatura; la entrada física y el "
      "control de frío **eligen** una cámara de la lista; se ve la ocupación de cada una; y los textos que ya existen se "
      "convierten en cámaras sin perder historia. La capacidad se mide en kg; los lotes por unidad se muestran aparte.\n")
    a("**Probar en la web** (perfil `prueba.almacen`):\n")
    a("1. Almacén → Cámaras: aparecen las cámaras creadas a partir de los textos viejos. Crear «Cámara 3», 500 kg, 0 a 4 °C. Probar un código repetido y una mínima mayor que la máxima: cada error en su campo.")
    a("2. Dar entrada a un lote de 120 kg en una cámara con 80 kg libres: el error dice la cámara y los kg, y sugiere otras con espacio. Elegir una sugerida y guardar.")
    a("3. Existencias: columna «Cámara», filtro por cámara y la ocupación arriba. La barra de la cámara usada subió.")
    a("4. Frío → Registrar: elegir la cámara y poner 7 °C: aparece el aviso de fuera de rango. Rechazar con inicio de falla: solo se bloquean los lotes de esa cámara.")
    a("5. Intentar desactivar y eliminar una cámara con stock: se rechaza con los kg. Eliminar una vacía y nueva: borrado físico.\n")
    a("### 3.4 Buscador en las listas largas\n")
    a("**Qué pasa.** Las listas desplegables de lotes, productos, clientes, existencias o pedidos crecen sin límite y hay que "
      "recorrerlas a mano. Hay 32 listas que se llenan con datos del sistema.\n")
    a("**Qué se espera.** Un único componente, sin librerías externas, que se activa con `data-buscar` en el `<select>`. Así "
      "el formulario, el `asp-for`, la validación y lo que se envía al servidor siguen exactamente igual. Las listas cortas de "
      "valores fijos (unidad, tipo, estado) no lo llevan.\n")
    a("**Probar en la web:** en cada una de las 32 listas, escribir parte del nombre (con y sin tilde, con mayúsculas), "
      "elegir con el teclado (flechas y Enter), guardar el formulario y comprobar que se guardó lo elegido. En Nueva orden "
      "y en Cotización, agregar una fila nueva y comprobar que también tiene buscador. Probar en el celular (o con la "
      "ventana angosta) que el texto no se sale de la caja.\n")
    a("### 3.5 Commits de Sebastián\n")
    a(commits_de("sebastian"))

    # ------------------------------------------------------------ Sofía
    a("## 4. Sofía: eliminar cualquier registro\n")
    a(resumen_prs("sofia"))
    a("### 4.1 Qué pasa y qué se espera\n")
    a("Hoy solo los clientes tienen `DELETE` (`Controllers/ClientesController.cs:83`), y la web ni siquiera lo usa. Todo lo "
      "demás se desactiva, se anula o se rechaza, también para el superadministrador. En Web III se perdieron 10 puntos por "
      "no tener CRUD completo. Se espera que **todo registro tenga «Eliminar»**, con dos modos:\n")
    a("- **Borrado físico** cuando nada lo referencia: el registro desaparece de la base.")
    a("- **Borrado lógico** cuando tiene historial: se marca `EliminadoEn`, `EliminadoPorId` y `MotivoEliminacion`; deja de "
      "aparecer en los listados y no se puede usar en operaciones nuevas, pero los pedidos, saldos y reportes viejos lo "
      "siguen mostrando. Se puede ver y restaurar desde la papelera.\n")
    a("Lo que mueve dinero o stock no se borra a escondidas: un pago, un cargo o una entrada vigente primero se **anulan** con "
      "sus reglas de siempre y después se marcan como eliminados, así los saldos y el stock no cambian solos. Las reglas "
      "de negocio valen para todos los perfiles: el permiso dice **quién** puede eliminar y la tabla 6 dice **qué** se puede eliminar.\n")
    a("### 4.2 Decisiones ya tomadas\n")
    a("- **Sin filtro global de EF Core.** Un `HasQueryFilter` ocultaría el producto de un pedido viejo cuando se carga con "
      "`Include`, y el pedido perdería sus detalles. Por eso los listados y las operaciones nuevas filtran con `.Vigentes()` y "
      "las consultas de historial no lo usan.")
    a("- **Permiso nuevo `registros.eliminar`**, solo para SUPERADMIN y PROPIETARIO. El `DELETE` de clientes que ya existe "
      "pasa a exigirlo.")
    a("- **El motivo es obligatorio** (la regla de `Validar.Motivo`: no vacío y hasta 1000 caracteres) y queda en la auditoría.")
    a("- **En esta ronda no hay purga automática ni anonimización.** Un proceso que borre periódicamente lo eliminado se "
      "llevaría historia de la que dependen los saldos. Queda escrito en la guía como trabajo futuro.\n")
    filas = []
    for g in ("maestros", "operacion", "comercial"):
        filas += R[g]
    a(tabla("Regla de eliminación de cada registro", ["Registro", "Borrado físico cuando", "Borrado lógico cuando", "Se rechaza cuando"], filas))
    a("Las cámaras, que crea Sebastián, siguen la misma regla: borrado físico si nunca tuvieron existencias ni controles, "
      "borrado lógico si tienen historial y rechazo si tienen stock.\n")
    a("### 4.3 Probar en la web\n")
    a("Con `prueba.propietario`, en cada una de las 23 pantallas de la tabla de commits:\n")
    a("1. Crear un registro nuevo y eliminarlo enseguida: «Se eliminó definitivamente.» y no aparece en ningún lado.")
    a("2. Eliminar uno con historial (por ejemplo, un producto con pedidos): «Se movió a la papelera porque tiene: pedidos.». "
      "Desaparece del listado y de las listas para elegir, pero el pedido viejo sigue mostrando el producto.")
    a("3. Intentar eliminar algo que la tabla 6 rechaza: el mensaje dice qué hacer primero.")
    a("4. Papelera: aparece lo del paso 2; restaurarlo y comprobar que vuelve al listado.")
    a("5. Con `prueba.ventas` el botón «Eliminar» no aparece, y entrar por la dirección lleva a «Sin permiso».")
    a("6. Auditoría: cada eliminación aparece con el modo y el motivo.\n")
    a("### 4.4 Commits de Sofía\n")
    a(commits_de("sofia"))

    # ------------------------------------------------------------ Victor
    a("## 5. Victor: errores que dicen dónde está el problema y tablero comercial\n")
    a(resumen_prs("victor"))
    a("### 5.1 Primero: el paquete con vulnerabilidad (V-A)\n")
    a("El 11 de diciembre, `dotnet build SGCPapi.sln --configuration Release --warnaserror` falla con «NU1903: El paquete "
      "Microsoft.Bcl.Cryptography 10.0.2 tiene una vulnerabilidad de gravedad alta conocida» (GHSA-jhxf-6qff-p2jg). Llega "
      "como dependencia indirecta y la corrige la versión 10.0.16. Con una referencia directa a esa versión en "
      "`src/SGCP.Api/SGCP.Api.csproj`, la compilación vuelve a «0 Errores»: se comprobó sobre una copia de `main`. Va "
      "antes que todo porque las dos CI de la API (`sprint1-mysql.yml` y `sqlserver.yml`) compilan con `--warnaserror`.\n")
    a("### 5.2 Errores con detalle\n")
    a("**Qué pasa.** La API ya puede devolver `detalles` (`Comun/ReglaException.cs:3`, `Comun/ErroresMiddleware.cs:12`), "
      "pero ninguna regla los llena, y la web solo lee `codigo` y `mensaje` (`Services/ClienteApiBase.cs:42-51`) y pone todo "
      "arriba del formulario (`Controllers/GestionControllerBase.cs:10`). Hay 275 errores de regla en 104 métodos, y muchos "
      "dicen «no encontrado» o «inválido» sin decir cuál.\n")
    a("**Qué se espera.** Cada error dice el **registro** (código o nombre), el **campo**, el **motivo** y **qué hacer**, "
      "y en la web aparece junto al campo. Algunos ejemplos:\n")
    a(tabla("Cómo cambian los mensajes", ["Hoy", "Después"], [
        ("Pedido no encontrado.", "No existe el pedido PED-0042. Puede haber sido eliminado; búscalo en la papelera."),
        ("El cargo tiene pagos aplicados; requiere resolución comercial.", "El cargo “Costilla · pedido PED-0042” tiene Bs 120 pagados. Anula primero los pagos REC-0007 y REC-0009."),
        ("Revisa los campos del formulario.", "Revisa 2 campos: Cantidad y Fecha prevista."),
        ("La previsión requiere producto activo, familia y unidad compatibles.", "(Lo resuelve Sebastián en S-C, con un mensaje por causa.)"),
    ]))
    a("En el inicio de sesión (`ServicioAutenticacion.Acceder`) el mensaje **no** dice si el usuario existe o si falló la "
      "clave: eso ayudaría a adivinar cuentas. Se mantiene «Usuario o contraseña incorrectos.» y solo se agrega el detalle de "
      "bloqueo cuando corresponde.\n")
    a("**Probar en la web:** por cada PR de mensajes, provocar al menos un error por archivo y capturarlo. Por ejemplo: "
      "Productos con un código repetido (el error en «Código»), Cotización con una fecha de vigencia pasada (el error en "
      "«Vigente hasta») y Pago mayor que el saldo (el error en «Importe», con el saldo en el mensaje).\n")
    a("### 5.3 Tablero comercial\n")
    a("**Qué pasa.** La pantalla de inicio (`Views/Inicio/Index.cshtml`, alimentada por `ResumenController`) muestra cuatro "
      "conteos y los últimos pedidos. El dueño no ve cuánto cobró ni cuánto vendió en el día.\n")
    a("**Qué se espera.** Un tablero como el de la figura 1, con las definiciones de la tabla siguiente. La figura es una "
      "maqueta con números de ejemplo: lo que se copia es la disposición, los bloques y los colores (los de `site.css`), "
      "no los números.\n")
    a("![Figura 1. Maqueta del tablero comercial del SGCP](../Sprint5/Maqueta_Tablero_CRM_SGCP.png)\n")
    a("*Figura 1.* Maqueta del tablero comercial. Generada con `99_Herramientas/pendientes_sgcp/maqueta_tablero.py`; los números son de ejemplo.\n")
    a(tabla("Qué significa cada cifra del tablero", ["Cifra", "Cómo se calcula", "Qué no cuenta"], [
        ("Cobrado", "Pagos no anulados con fecha del día (hora de Bolivia), **incluidas las señas**, recibidos en el local o al entregar. Separado por medio.", "Pedidos sin pago; pagos anulados"),
        ("Vendido", "Cargos no anulados con fecha del día, de pedidos no cancelados. Separado por retiro en el local o a domicilio.", "Cotizaciones; pedidos cancelados"),
        ("Por cobrar", "Cargos no anulados menos pagos aplicados no anulados (lo mismo que `saldos`). «Vencido» es lo que pasó su `CondicionPago.Vencimiento`.", "Cargos anulados"),
        ("Señas de hoy", "Señas del día y cuántas siguen sin resolver. Ya están dentro de Cobrado; se muestran aparte solo como detalle.", "—"),
    ]))
    a("La seña cuenta como cobrada el día que se recibe, porque es dinero que entró. Si después se devuelve, el acuerdo de "
      "devolución queda en la seña y el tablero lo refleja el día de la devolución, no reescribiendo el día anterior.\n")
    a("**Probar en la web:** con `prueba.propietario`, registrar hoy un pago de Bs 100 en efectivo y una seña de Bs 50 por "
      "QR: Cobrado sube 150 (efectivo 100, QR 50) y Señas de hoy muestra 50. Confirmar un pedido de Bs 200: Vendido sube 200 "
      "y Por cobrar sube 200. Cambiar el rango de fechas y comprobar que el gráfico cambia. Entrar con `prueba.almacen`: "
      "solo se ven los bloques de inventario y alertas. Entrar como comprador: sigue viendo su resumen de siempre. Probar con "
      "la ventana angosta.\n")
    a("### 5.4 Commits de Victor\n")
    a(commits_de("victor"))

    # ------------------------------------------------------------ cierre
    a("## 6. Comprobación automática del avance\n")
    a("`SGCPdocumentacion/99_Herramientas/pendientes_sgcp/comprobar.py` revisa los cuatro repositorios sin modificar nada: "
      "trae `origin/main`, cuenta los commits de cada integrante con la misma regla del Excel (sin commits de fusión) y busca "
      "en el código las marcas de cada PR (archivos, rutas y códigos de error de este documento). También avisa si encuentra "
      "commits con `Co-Authored-By` o PR fusionados con squash.\n")
    a("```")
    a("cd Modelado_Chancheria   # la carpeta que tiene los cuatro repositorios")
    a("python3 SGCPdocumentacion/99_Herramientas/pendientes_sgcp/comprobar.py --persona todos")
    a("python3 SGCPdocumentacion/99_Herramientas/pendientes_sgcp/comprobar.py --persona sofia --compilar")
    a("```\n")
    a("Con `--compilar` además corre los comandos de 2.6 sobre una copia limpia de `origin/main`, así se ve si lo fusionado "
      "compila y pasa las pruebas, sin tocar la carpeta de trabajo de nadie.\n")
    a("## 7. Cómo se cierra\n")
    a("El domingo 13 a las 23:59 tiene que cumplirse todo esto:\n")
    a("1. Los 28 PR de las secciones 3 a 5 están fusionados en `main` con merge commit.")
    a("2. `comprobar.py --persona todos --compilar` muestra cada PR como hecho, la compilación sin errores, los verificadores sin «FALLÓ» y cada integrante con 118 commits o más.")
    a("3. Cada PR tiene sus capturas de la web y la revisión de otro integrante.")
    a("4. Las carpetas `00_Definicion/Evidencias_Pendientes_Sprint5/<nombre>/` tienen las capturas con su `LEEME.md`.")
    a("5. Nadie fusionó con squash ni dejó líneas `Co-Authored-By`.\n")
    a("Si algo de este documento no coincide con el código, o una regla de la tabla 6 no se puede cumplir, se avisa en el "
      "grupo con la línea exacta **antes** de inventar otra solución.\n")
    return "\n".join(md)

if __name__ == "__main__":
    open(sys.argv[1], "w", encoding="utf-8").write(documento())
    print("Enunciado escrito en", sys.argv[1], "·", tablas[0], "tablas")
