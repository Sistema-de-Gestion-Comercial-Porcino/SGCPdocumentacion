"""Comprueba el avance de los pendientes del SGCP (enunciado del 11 dic 2026) sin modificar nada.

Uso (desde la carpeta que tiene los cuatro repositorios):
    python3 SGCPdocumentacion/99_Herramientas/pendientes_sgcp/comprobar.py [--persona sebastian|sofia|victor|todos]
                                                                           [--base CARPETA] [--sin-fetch] [--compilar]
Qué hace:
  1. `git fetch` de cada repositorio y lectura de origin/main (no cambia la rama ni los archivos de nadie).
  2. Cuenta los commits sin fusión de cada integrante, con la misma tabla de autores del Excel de gestión.
  3. Busca en origin/main las marcas de cada PR del enunciado (archivos, rutas y códigos de error).
  4. Avisa si hay commits con Co-Authored-By o con forma de squash «(#N)» desde el 11 dic.
  5. Con --compilar, clona origin/main de SGCPapi y SGCPuiweb en una carpeta temporal y corre los comandos de 2.6.
Sale con código 0 si todo lo de la persona pedida está hecho, y 1 si falta algo.
"""
import argparse, re, shutil, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from commits import PERSONAS, METODOS, total

AUTORES = {  # igual que 99_Herramientas/integrador_20261129/datos_sprints.py
    "SuperGenio56": "dario", "Dario Haziel Tambo Parra": "dario",
    "sebaxtianmur89": "sebastian", "Candombe .": "sebastian",
    "sof1345": "sofia", "Sofia Cuellar Roca": "sofia",
    "VictorManrique01": "victor",
}
REPOS = ["SGCPapi", "SGCPuiweb", "SGCPuimovil", "SGCPdocumentacion"]
DESDE = "2026-12-11"
A, W, D = "SGCPapi", "SGCPuiweb", "SGCPdocumentacion"
API, WEB = "src/SGCP.Api/", "src/SGCP.Web/"

# (PR, repo, tipo, patrón, ruta o mínimo, descripción)
MARCAS = [
    ("S-A", A, "texto", "PESAJE_CANTIDAD_INVALIDA", API, "regla de cantidad entera"),
    ("S-A", A, "texto", "PESAJE_UNIDAD_SIN_PESO", API, "rechazo de bruto y tara por unidad"),
    ("S-A", A, "archivo", "tests/SGCP.Verificacion/PendientesSebastian.cs", None, "verificador de Sebastián"),
    ("S-B", W, "texto", r'asp-for="Cantidad"', WEB + "Views/Almacen/Pesar.cshtml", "campo Cantidad en Pesar"),
    ("S-C", A, "texto", "PREVISION_PRODUCTO_INACTIVO", API, "error con nombre de producto"),
    ("S-C", A, "texto", "PREVISION_FAMILIA_INCOMPATIBLE", API, "error de familia por tipo de orden"),
    ("S-D", W, "texto", "data-familia", WEB + "Views/Produccion/Nueva.cshtml", "familia en las opciones"),
    ("S-E", A, "archivo", API + "Dominio/Entidades/Camara.cs", None, "entidad Camara"),
    ("S-E", A, "texto", "api/v1/camaras", API, "rutas de cámaras"),
    ("S-E", A, "texto", "CAMARA_SIN_ESPACIO", API, "regla de espacio"),
    ("S-E", A, "patron_archivo", r"_Camaras\.cs$", API + "Datos/Migraciones/", "migración MySQL"),
    ("S-E", A, "patron_archivo", r"_Camaras\.cs$", API + "Datos/MigracionesSqlServer/", "migración SQL Server"),
    ("S-F", W, "archivo", WEB + "Views/Camaras/Index.cshtml", None, "listado de cámaras"),
    ("S-F", W, "archivo", WEB + "Services/CamarasApi.cs", None, "cliente de cámaras"),
    ("S-G", W, "conteo", "data-buscar", (WEB + "Views/", 32), "buscador en 32 listas"),
    ("S-H", D, "archivo", "00_Definicion/Camaras_y_ubicaciones.md", None, "guía de cámaras"),
    ("S-H", D, "archivo", "00_Definicion/Evidencias_Pendientes_Sprint5/Sebastian/LEEME.md", None, "evidencias"),
    ("F-A", A, "archivo", API + "Dominio/IEliminable.cs", None, "interfaz IEliminable"),
    ("F-A", A, "archivo", API + "Servicios/ServicioEliminacion.cs", None, "servicio de eliminación"),
    ("F-A", A, "texto", "registros.eliminar", API + "Datos/DatosIniciales.cs", "permiso registros.eliminar"),
    ("F-A", A, "patron_archivo", r"_EliminacionLogica\.cs$", API + "Datos/Migraciones/", "migración MySQL"),
    ("F-A", A, "patron_archivo", r"_EliminacionLogica\.cs$", API + "Datos/MigracionesSqlServer/", "migración SQL Server"),
    ("F-A", A, "archivo", "tests/SGCP.Verificacion/Eliminacion.cs", None, "verificador de eliminación"),
    ("F-B", W, "texto", "registros.eliminar", WEB, "botón según permiso"),
    ("F-C", A, "conteo", r"HttpDelete", (API + "Controllers/", 9), "DELETE de datos maestros"),
    ("F-D", W, "conteo", r"\.Eliminar\(", (WEB + "Controllers/", 9), "acciones Eliminar de maestros"),
    ("F-E", A, "conteo", r"HttpDelete", (API + "Controllers/", 16), "DELETE de operación"),
    ("F-F", W, "conteo", r"\.Eliminar\(", (WEB + "Controllers/", 16), "acciones Eliminar de operación"),
    ("F-G", A, "conteo", r"HttpDelete", (API + "Controllers/", 23), "DELETE comerciales"),
    ("F-H", W, "conteo", r"\.Eliminar\(", (WEB + "Controllers/", 23), "acciones Eliminar comerciales"),
    ("F-I", A, "texto", "api/v1/papelera", API, "papelera"),
    ("F-J", W, "archivo", WEB + "Views/Papelera/Index.cshtml", None, "pantalla de papelera"),
    ("F-K", D, "archivo", "00_Definicion/Eliminacion_de_registros.md", None, "guía de eliminación"),
    ("F-K", D, "archivo", "00_Definicion/Evidencias_Pendientes_Sprint5/Sofia/LEEME.md", None, "evidencias"),
    ("V-A", A, "texto", r'Microsoft\.Bcl\.Cryptography" Version="10\.0\.16"', API + "SGCP.Api.csproj", "paquete corregido"),
    ("V-B", A, "archivo", API + "Comun/DetalleError.cs", None, "DetalleError"),
    ("V-B", A, "archivo", "tests/SGCP.Verificacion/ErroresYTablero.cs", None, "verificador de Victor"),
    ("V-C", W, "texto", "Detalles", WEB + "Services/ClienteApiBase.cs", "la web lee los detalles"),
    ("V-G", A, "archivo", API + "Comun/HoraBolivia.cs", None, "día en hora de Bolivia"),
    ("V-G", A, "texto", "api/v1/tablero", API, "endpoint del tablero"),
    ("V-H", W, "archivo", WEB + "wwwroot/lib/chartjs/chart.umd.min.js", None, "Chart.js local"),
    ("V-H", W, "texto", "TableroDto", WEB, "DTO del tablero"),
    ("V-I", D, "archivo", "00_Definicion/Tablero_comercial.md", None, "guía del tablero"),
    ("V-I", D, "archivo", "00_Definicion/Evidencias_Pendientes_Sprint5/Victor/LEEME.md", None, "evidencias"),
]
# V-D, V-E y V-F: cada archivo de la lista de mensajes debe usar DetalleError (o el atajo EnCampo)
for pr, archivo, metodos in METODOS:
    if "*" not in archivo:
        marca = (pr, A, "texto", r"DetalleError|EnCampo\(", API + archivo, f"detalle en {archivo.split('/')[-1]}")
        if marca not in MARCAS:
            MARCAS.append(marca)

def git(repo, *args, check=True):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if check and r.returncode not in (0, 1):
        raise RuntimeError(f"git {' '.join(args)} en {repo}: {r.stderr.strip()}")
    return r.stdout

def archivos(repo):
    return git(repo, "ls-tree", "-r", "--name-only", "origin/main").splitlines()

def cumple(base, cache, marca):
    _, repo, tipo, patron, donde, _ = marca
    lista = cache.setdefault(repo, archivos(base / repo))
    if tipo == "archivo":
        return patron in lista
    if tipo == "patron_archivo":
        return any(f.startswith(donde) and re.search(patron, f) for f in lista)
    ruta, minimo = (donde, 1) if tipo == "texto" else donde
    salida = git(base / repo, "grep", "-c", "-E", patron, "origin/main", "--", ruta)
    cuenta = sum(int(l.rsplit(":", 1)[1]) for l in salida.splitlines() if l.rsplit(":", 1)[-1].isdigit())
    return cuenta >= minimo if tipo == "conteo" else cuenta > 0

def compilar():
    print("\n== Compilación y verificadores sobre una copia limpia de origin/main")
    ok = True
    with tempfile.TemporaryDirectory(prefix="sgcp-comprobar-") as tmp:
        pasos = [
            ("SGCPapi", ["dotnet", "build", "SGCPapi.sln", "--configuration", "Release", "--warnaserror"], r"\b0 (Errores|Error\(s\))"),
            ("SGCPapi", ["dotnet", "run", "--project", "tests/SGCP.Verificacion", "--configuration", "Release", "--", "--s234-sqlite"], r"RESULTADO Clientes REST"),
            ("SGCPapi", ["dotnet", "tool", "restore"], None),
            ("SGCPapi", ["dotnet", "ef", "migrations", "has-pending-model-changes", "--project", "src/SGCP.Api", "--context", "SgcpContext"], r"No changes"),
            ("SGCPapi", ["dotnet", "ef", "migrations", "has-pending-model-changes", "--project", "src/SGCP.Api", "--context", "SgcpContextSqlServer"], r"No changes"),
            ("SGCPuiweb", ["dotnet", "build", "SGCPuiweb.sln", "--configuration", "Release", "--warnaserror"], r"\b0 (Errores|Error\(s\))"),
            ("SGCPuiweb", ["dotnet", "run", "--project", "tests/SGCP.Web.Verificacion", "--configuration", "Release"], r"RESULTADO WEB"),
        ]
        for repo in ("SGCPapi", "SGCPuiweb"):
            copia = Path(tmp) / repo
            subprocess.run(["git", "init", "-q", str(copia)], check=True)
            subprocess.run(["git", "-C", str(copia), "fetch", "-q", str(BASE / repo), "refs/remotes/origin/main"], check=True)
            subprocess.run(["git", "-C", str(copia), "checkout", "-q", "FETCH_HEAD"], check=True)
        for repo, cmd, esperado in pasos:
            r = subprocess.run(cmd, cwd=Path(tmp) / repo, capture_output=True, text=True)
            texto = r.stdout + r.stderr
            bien = r.returncode == 0 and "FALLÓ" not in texto and (esperado is None or re.search(esperado, texto))
            ok &= bool(bien)
            lineas = [l for l in texto.strip().splitlines() if l.strip()]
            error = next((l for l in lineas if "FALLÓ" in l or re.search(r"\berror\b", l, re.I)), None)
            ultima = (error if not bien and error else (lineas[-1] if lineas else "")).strip()
            print(f"  {'OK ' if bien else 'MAL'} {repo}: {' '.join(cmd[:4])}… → {ultima[:110]}")
    return ok

ap = argparse.ArgumentParser()
ap.add_argument("--persona", default="todos", choices=["sebastian", "sofia", "victor", "todos"])
ap.add_argument("--base", default=str(Path(__file__).resolve().parents[3]))
ap.add_argument("--sin-fetch", action="store_true")
ap.add_argument("--compilar", action="store_true")
op = ap.parse_args()
BASE = Path(op.base)
faltan = [r for r in REPOS if not (BASE / r / ".git").exists()]
if faltan:
    sys.exit(f"No encuentro {', '.join(faltan)} dentro de {BASE}. Usa --base con la carpeta de los cuatro repositorios.")
if not op.sin_fetch:
    for r in REPOS:
        git(BASE / r, "fetch", "-q", "origin")

cuentas, avisos = {k: 0 for k in ("dario", "sebastian", "sofia", "victor")}, []
for r in REPOS:
    for linea in git(BASE / r, "log", "origin/main", "--no-merges", "--format=%an%x1f%ad%x1f%s%x1f%(trailers:key=Co-authored-by,valueonly,separator=;)",
                     "--date=short").splitlines():
        autor, fecha, asunto, coautor = (linea.split("\x1f") + ["", "", "", ""])[:4]
        quien = AUTORES.get(autor)
        if quien:
            cuentas[quien] += 1
        else:
            avisos.append(f"{r}: autor «{autor}» no está en la tabla del Excel; su commit «{asunto[:60]}» no se cuenta")
        if fecha >= DESDE and coautor.strip():
            avisos.append(f"{r}: «{asunto[:70]}» tiene Co-authored-by")
        if fecha >= DESDE and re.search(r"\(#\d+\)$", asunto):
            avisos.append(f"{r}: «{asunto[:70]}» parece fusionado con squash")

meta = cuentas["dario"]
print(f"== Commits en main (sin fusiones). Meta: los de Dario = {meta}")
for clave, nombre, corto, prs in PERSONAS:
    falta = max(0, meta - cuentas[clave])
    print(f"  {corto:<10} {cuentas[clave]:>4}   {'llegó a la meta' if not falta else f'le faltan {falta}'}")

cache, pendiente = {}, False
for clave, nombre, corto, prs in PERSONAS:
    if op.persona not in ("todos", clave):
        continue
    print(f"\n== {nombre}: {total(prs)} commits planificados en {len(prs)} PR")
    for pr in prs:
        marcas = [m for m in MARCAS if m[0] == pr["clave"]]
        hechas = [m for m in marcas if cumple(BASE, cache, m)]
        estado = "hecho" if marcas and len(hechas) == len(marcas) else f"faltan {len(marcas) - len(hechas)} de {len(marcas)}"
        pendiente |= len(hechas) != len(marcas)
        print(f"  {pr['clave']} {pr['version']:<8} {pr['repo']:<18} {estado}")
        for m in marcas:
            if m not in hechas:
                print(f"       · falta: {m[5]}")
    falta = max(0, meta - cuentas[clave])
    pendiente |= falta > 0

if avisos:
    print("\n== Avisos")
    for a in avisos:
        print("  ·", a)
    pendiente |= any("Co-authored-by" in a or "squash" in a for a in avisos)
if op.compilar and not compilar():
    pendiente = True
print("\nResultado:", "todo lo pedido está en main" if not pendiente else "todavía falta algo (ver arriba)")
sys.exit(1 if pendiente else 0)
