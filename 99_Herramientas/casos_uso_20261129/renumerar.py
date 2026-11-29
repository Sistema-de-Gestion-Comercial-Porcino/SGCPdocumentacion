"""Sprint 5 · Casos de uso numerados de arriba hacia abajo (recomendación del docente de Proyecto de Sistemas).

La numeración sigue el orden vertical del diagrama ordenado a mano por el equipo: no se mueve ningún elemento.
También ajusta los actores a los accesos definitivos (SGCPapi v5.1.8):
- Administrador consulta Gestión de costos (nuevo CU07): línea nueva, sin tocar las existentes.
- Responsable de entrega ya no consulta Productos (nuevo CU06): se quita esa línea.

Hace, en este orden:
1. Reemplaza CUxx por su número nuevo en todos los .mdj de 02_Ingenieria_de_Software (salvo DER/Respaldo), en una sola pasada.
2. Renombra los diagramas por caso (CUxx_Actividad, _Colaboracion, _Objetos, _Secuencia) y sus PDF de revisión.
3. Ajusta asociaciones y documentación del diagrama de casos de uso (ambas copias) y ordena los casos en el árbol del modelo.
Uso: python3 renumerar.py <raíz de SGCPdocumentacion>. Solo se ejecuta una vez: deja la marca .renumerado_20261129.
"""
import base64, copy, json, os, re, subprocess, sys

RAIZ = os.path.abspath(sys.argv[1])
MARCA = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".renumerado_20261129")
# viejo -> nuevo, por posición vertical en el diagrama
MAPA = {"01": "01", "13": "02", "02": "03", "14": "04", "03": "05", "07": "06", "04": "07", "05": "08",
        "06": "09", "08": "10", "09": "11", "10": "12", "11": "13", "12": "14", "15": "15"}
assert sorted(MAPA.values()) == sorted(MAPA) and len(MAPA) == 15
PATRON = re.compile(r"\bCU(0[1-9]|1[0-5])\b")
def renumerar(texto): return PATRON.sub(lambda m: "CU" + MAPA[m.group(1)], texto)

if os.path.exists(MARCA):
    sys.exit("Ya se renumeró (existe la marca); no se aplica dos veces.")
ING = os.path.join(RAIZ, "02_Ingenieria_de_Software")

# 1. Texto de los modelos
mdjs = []
for base, dirs, files in os.walk(ING):
    if "Respaldo" in base.split(os.sep): continue
    mdjs += [os.path.join(base, f) for f in files if f.endswith(".mdj")]
cambiados = 0
for f in mdjs:
    t = open(f, encoding="utf-8").read(); n = renumerar(t)
    if n != t: open(f, "w", encoding="utf-8").write(n); cambiados += 1

# 2. Archivos por caso: dos fases (temporal y final) para que ningún nombre pise a otro.
def git(*a): subprocess.run(["git", "-C", RAIZ, *a], check=True)
movidos = []
carpetas = ["02_Colaboracion", "03_Objetos", "05_Actividades", "06_Secuencias"] + \
    [os.path.join("PDFentrega", "03_Revision", c) for c in ("02_Secuencias", "04_Actividades", "06_Colaboracion", "09_Objetos")]
for c in carpetas:
    d = os.path.join(ING, c)
    for f in sorted(os.listdir(d)):
        m = re.match(r"CU(\d\d)_(.+)$", f)
        if m and MAPA[m.group(1)] != m.group(1):
            tmp = os.path.join(d, "_tmp_" + f); git("mv", os.path.join(d, f), tmp)
            movidos.append((tmp, os.path.join(d, "CU" + MAPA[m.group(1)] + "_" + m.group(2))))
for tmp, final in movidos: git("mv", tmp, final)

# 3. Diagrama de casos de uso
def nuevo_id(): return base64.b64encode(os.urandom(11)).decode()
DOC = {  # agregados y reemplazos de la documentación, por número NUEVO
    "CU06": [("Actores directos: Administrador, Ventas, Comprador, Producción, Almacén, Responsable de entrega, Finanzas.",
              "Actores directos: Administrador, Ventas, Comprador, Producción, Almacén, Finanzas."),
             ("El comprador y el personal operativo solo consultan.",
              "Administrador y Producción gestionan productos y clasificaciones (crear, editar, activar y desactivar); el resto solo consulta.")],
    "CU07": [("Actores directos: Propietario, Finanzas, Ventas.", "Actores directos: Propietario, Administrador, Finanzas, Ventas."),
             ("; Ventas consulta.", "; Ventas y Administrador consultan sin editar.")],
    "CU10": [("Producción e inventario: control sanitario", "Gestión de producción: control sanitario")],
    "CU11": [("Producción e inventario: existencias", "Gestión de inventario: existencias"),
             ("cuándo.", "cuándo. Producción consulta Pedidos por preparar para planificar el desposte; la reserva la hace Almacén. El Responsable de entrega controla el frío de sus entregas.")],
    "CU13": [("Ventas prepara, despacha y registra la recepción solo de sus retiros en el local.",
              "Ventas prepara, despacha y registra la recepción solo de sus retiros en el local. Las rutas y los transportes los gestiona el Administrador; el repartidor atiende sus entregas desde la app (permiso entregas.repartir) y finaliza su ruta.")],
}
# actor, caso nuevo, ruta ortogonal. Sale del borde superior del Administrador (entre sus líneas a CU01 y CU06),
# sube por x 640 (entre las verticales x 616 y x 656) y entra a CU07 en y 1336, 16 px bajo la línea del Propietario (1320).
NUEVAS = [("Administrador", "CU07", "436:1569;496:1536;640:1536;640:1336;1149:1336")]
QUITAR = [("Responsable de entrega", "CU06")]

def ajustar(ruta):
    d = json.load(open(ruta, encoding="utf-8")); idx = {}
    def indexar(o):
        if isinstance(o, dict):
            if "_id" in o: idx[o["_id"]] = o
            for v in o.values(): indexar(v)
        elif isinstance(o, list):
            for v in o: indexar(v)
    indexar(d)
    casos = {o["name"][:4]: o for o in idx.values() if o.get("_type") == "UMLUseCase"}
    actores = {o["name"]: o for o in idx.values() if o.get("_type") == "UMLActor"}
    vistas = {}
    for o in idx.values():
        if o.get("_type") in ("UMLActorView", "UMLUseCaseView"):
            n = idx[o["model"]["$ref"]]["name"]; vistas[n[:4] if n.startswith("CU") else n] = o
    for cu, cambios in DOC.items():
        for a, b in cambios:
            doc = casos[cu].get("documentation", "")
            if b not in doc:
                assert a in doc, (cu, a); casos[cu]["documentation"] = doc.replace(a, b, 1)
    def asociacion(actor, caso):
        for o in idx.values():
            if o.get("_type") == "UMLAssociation" and {o["end1"]["reference"]["$ref"], o["end2"]["reference"]["$ref"]} == {actor["_id"], caso["_id"]}:
                return o
    for actor_n, cu in QUITAR:
        m = asociacion(actores[actor_n], casos[cu])
        if m is None: continue
        padre = idx[m["_parent"]["$ref"]]; padre["ownedElements"].remove(m)
        for o in list(idx.values()):
            if o.get("_type") == "UMLAssociationView" and o["model"]["$ref"] == m["_id"]:
                idx[o["_parent"]["$ref"]]["ownedViews"].remove(o)
    adm = actores["Administrador"]
    plantilla_m = next(o for o in idx.values() if o.get("_type") == "UMLAssociation" and o["end1"]["reference"]["$ref"] == adm["_id"])
    plantilla_v = next(o for o in idx.values() if o.get("_type") == "UMLAssociationView" and o["model"]["$ref"] == plantilla_m["_id"])
    cola_es_actor = plantilla_v["tail"]["$ref"] == vistas["Administrador"]["_id"]
    for actor_n, cu, puntos in NUEVAS:
        if asociacion(actores[actor_n], casos[cu]): continue
        c = copy.deepcopy([plantilla_m, plantilla_v]); mapa = {}
        def ids(o):
            if isinstance(o, dict):
                if "_id" in o: mapa[o["_id"]] = nuevo_id()
                for v in o.values(): ids(v)
            elif isinstance(o, list):
                for v in o: ids(v)
        ids(c); s = json.dumps(c, ensure_ascii=False)
        for a, b in mapa.items(): s = s.replace(f'"{a}"', f'"{b}"')
        m, v = json.loads(s)
        m["end1"]["reference"]["$ref"] = actores[actor_n]["_id"]; m["end2"]["reference"]["$ref"] = casos[cu]["_id"]
        v["tail" if cola_es_actor else "head"]["$ref"] = vistas[actor_n]["_id"]
        v["head" if cola_es_actor else "tail"]["$ref"] = vistas[cu]["_id"]
        v["points"] = puntos
        idx[plantilla_m["_parent"]["$ref"]]["ownedElements"].append(m)
        idx[plantilla_v["_parent"]["$ref"]]["ownedViews"].append(v)
    # Árbol del modelo: los casos en orden numérico, en el lugar que ya ocupaban.
    for o in idx.values():
        hijos = o.get("ownedElements") if isinstance(o, dict) else None
        if not hijos: continue
        pos = [i for i, h in enumerate(hijos) if h.get("_type") == "UMLUseCase"]
        orden = sorted((hijos[i] for i in pos), key=lambda h: h["name"])
        for i, h in zip(pos, orden): hijos[i] = h
    open(ruta, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent="\t"))

for r in ("01_Generales", "Entrega"): ajustar(os.path.join(ING, r, "Casos_de_Uso_SGCC.mdj"))
open(MARCA, "w").write("renumerado\n")
print(f"{cambiados} modelos con texto renumerado; {len(movidos)} archivos renombrados; casos de uso ajustados")
