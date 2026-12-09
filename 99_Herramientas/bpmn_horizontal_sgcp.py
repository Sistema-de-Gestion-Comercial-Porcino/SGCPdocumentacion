"""BPMN horizontal propuesto del SGCP: el mismo flujo del BPM vertical, de izquierda a derecha.

Un pool por tramo con un carril por perfil que participa. El sistema no es un carril: sus pasos son
tareas de servicio («En SGCP: …», en verde) dentro del carril de quien las dispara. Los círculos con
letra son eventos de enlace (lanzar / capturar). Uso: python3 bpmn_horizontal_sgcp.py <salida.mdj>
"""
import itertools, base64, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpm_vertical_sgcp import TRAMOS, CARRILES, envolver, medir

LANE_OF = {s: n for n, slots in CARRILES for s in slots}
ORDEN = [s for _, slots in CARRILES for s in slots]
X0 = 60
POOL_BAND, LANE_BAND = 40, 44
STEP = 330                    # paso entre columnas del flujo
SLOT_H = 250                  # alto de cada sub-carril
TRACKS = (16, 30, 44, 58)     # pistas verticales en el hueco tras cada columna
AZUL, VERDE, AMARILLO = "#f1f5fb", "#def1e6", "#fff0c2"
LINEA, LINEA_SI, LINEA_NO = "#344252", "#216247", "#944829"
# medio tamaño (a lo largo del flujo, a lo ancho) por tipo de nodo
HALF = {"act": (125, 56), "sys": (125, 56), "dec": (32, 32), "merge": (32, 32), "cin": (22, 22), "cout": (22, 22),
        "start": (20, 20), "end": (20, 20)}

_n = itertools.count(1)
def nid():
    return base64.b64encode(b"SGCPbpmn" + next(_n).to_bytes(4, "big")).decode()
def ref(o):
    return {"$ref": o["_id"]}

def main(salida):
    proyecto = {"_type": "Project", "_id": nid(), "name": "BPMN propuesto — SGCP", "ownedElements": [], "documentVersion": 1}
    proc = {"_type": "BPMNProcess", "_id": nid(), "_parent": ref(proyecto), "name": "BPMN propuesto — SGCP", "ownedElements": [],
            "documentation": "BPMN propuesto del SGCP. Mismo flujo que el BPM vertical. Un pool por tramo (vistas del mismo participante); "
                             "un carril por perfil; los pasos del sistema son tareas de servicio en el carril de quien los dispara."}
    proyecto["ownedElements"].append(proc)
    dg = {"_type": "BPMNDiagram", "_id": nid(), "_parent": ref(proc), "name": "BPMN propuesto — SGCP", "defaultDiagram": True, "ownedViews": []}
    proc["ownedElements"].append(dg)
    V = dg["ownedViews"]
    part = {"_type": "BPMNParticipant", "_id": nid(), "_parent": ref(proc), "name": "Chanchería — proceso comercial con SGCP", "ownedElements": []}
    proc["ownedElements"].append(part)
    lanes = {}
    for nombre, _ in CARRILES:
        l = {"_type": "BPMNLane", "_id": nid(), "_parent": ref(part), "name": nombre, "ownedElements": []}
        part["ownedElements"].append(l); lanes[nombre] = l

    def texto(t, left, top, w, h, tam, bold=False, color="#202735", align=None):
        v = {"_type": "UMLTextView", "_id": nid(), "_parent": ref(dg), "lineColor": "#303744", "fontColor": color,
             "font": f"Arial;{tam};{1 if bold else 0}", "parentStyle": False, "showShadow": False,
             "left": left, "top": top, "width": w, "height": h, "text": t, "wordWrap": True}
        if align is not None:
            v["horizontalAlignment"] = align
        V.append(v); return v

    def etiqueta_nodo(v, m):
        l = {"_type": "NodeLabelView", "_id": nid(), "_parent": ref(v), "model": ref(m), "visible": False, "font": "Arial;16;0",
             "parentStyle": False, "left": v["left"], "top": v["top"] + v["height"] + 4, "width": 200, "alpha": -1.5707963267948966,
             "distance": 40, "wordWrap": True}
        v["subViews"].append(l); v["nameLabel"] = ref(l)

    ancho_max = 0
    for tr in TRAMOS:
        filas = max(n[2] for n in tr["n"]) + 1
        ancho_max = max(ancho_max, POOL_BAND + LANE_BAND + 60 + filas * STEP)
    ANCHO = ancho_max

    texto("BPMN propuesto — Sistema de Gestión Comercial Porcino (SGCP)", X0, 25, ANCHO, 45, 30, True)
    texto("Lectura de izquierda a derecha, del tramo 00 al 06. Cada carril es un perfil del sistema; el SGCP no es un carril.", X0, 85, ANCHO, 30, 21)
    texto("Verde: tarea de servicio, lo que hace el SGCP (registra, valida o calcula). Celeste: tarea de usuario. Amarillo: compuerta exclusiva.", X0, 120, ANCHO, 30, 21)
    texto("Círculo doble con letra: evento de enlace. Mayúscula: continúa en el tramo siguiente. Minúscula: regresa dentro del mismo tramo.", X0, 155, ANCHO, 30, 21)

    top = 240
    for k, tr in enumerate(TRAMOS):
        usados = {n[1] for n in tr["n"]} | {e[2][3:] for e in tr["e"] if e[2].startswith("rv:")}
        slots = [s for s in ORDEN if s in usados]
        carriles = []
        for s in slots:
            if not carriles or carriles[-1][0] != LANE_OF[s]:
                carriles.append([LANE_OF[s], []])
            carriles[-1][1].append(s)
        texto(f"{tr['t']}   ({tr['rf']})", X0, top, ANCHO, 40, 26, True, "#1d3557")
        ptop = top + 50
        alto = SLOT_H * len(slots)
        pool = {"_type": "BPMNPoolView", "_id": nid(), "_parent": ref(dg), "model": ref(part), "subViews": [], "containedViews": [],
                "lineColor": "#303744", "fillColor": "#ffffff", "fontColor": "#202735", "font": "Arial;18;1", "parentStyle": False,
                "showShadow": False, "containerChangeable": True, "left": X0, "top": ptop, "width": ANCHO, "height": alto}
        pl = {"_type": "LabelView", "_id": nid(), "_parent": ref(pool), "lineColor": "#303744", "fontColor": "#202735", "font": "Arial;18;1",
              "parentStyle": True, "left": X0 + 5, "top": ptop, "width": 30, "height": alto, "text": part["name"], "verticalAlignment": 3}
        pool["subViews"].append(pl); pool["nameLabel"] = ref(pl); V.append(pool)
        A_C, lane_v = {}, {}
        y = ptop
        for nombre, ss in carriles:
            lv = {"_type": "BPMNLaneView", "_id": nid(), "_parent": ref(dg), "model": ref(lanes[nombre]), "subViews": [], "containedViews": [],
                  "containerView": ref(pool), "lineColor": "#303744", "fillColor": "#f7f9fc", "fontColor": "#202735", "font": "Arial;18;1",
                  "parentStyle": False, "showShadow": False, "containerChangeable": True,
                  "left": X0 + POOL_BAND, "top": y, "width": ANCHO - POOL_BAND, "height": SLOT_H * len(ss)}
            ll = {"_type": "LabelView", "_id": nid(), "_parent": ref(lv), "lineColor": "#303744", "fontColor": "#202735", "font": "Arial;18;1",
                  "parentStyle": True, "left": X0 + POOL_BAND + 5, "top": y, "width": 30, "height": lv["height"], "text": nombre, "verticalAlignment": 3}
            lv["subViews"].append(ll); lv["nameLabel"] = ref(ll)
            V.append(lv); pool["containedViews"].append(ref(lv))
            for s in ss:
                A_C[s] = y + SLOT_H / 2; lane_v[s] = lv; y += SLOT_H
        F0 = X0 + POOL_BAND + LANE_BAND + 60 + 125

        nodos = {}
        for (i, col, fila, tipo, txt) in tr["n"]:
            hf, ha = HALF[tipo]
            F, A = F0 + fila * STEP, A_C[col]
            if tipo == "cin" and txt.islower():
                A = A - 56 - 40          # sobre la tarea a la que regresa
            lane = lanes[LANE_OF[col]]
            ident = f"T{k}_{i}"
            if tipo in ("act", "sys"):
                m = {"_type": "BPMNServiceTask" if tipo == "sys" else "BPMNUserTask", "_id": nid(), "_parent": ref(lane), "name": txt,
                     "documentation": txt, "id": ident}
                v = {"_type": "BPMNTaskView", "_id": nid(), "_parent": ref(dg), "model": ref(m), "subViews": [], "containerView": ref(lane_v[col]),
                     "lineColor": "#303744", "fillColor": VERDE if tipo == "sys" else AZUL, "fontColor": "#202735", "font": "Arial;16;0",
                     "parentStyle": False, "showShadow": False, "containerChangeable": True,
                     "left": F - hf, "top": A - ha, "width": 2 * hf, "height": 2 * ha}
                lab = {"_type": "LabelView", "_id": nid(), "_parent": ref(v), "lineColor": "#303744", "fillColor": v["fillColor"],
                       "fontColor": "#202735", "font": "Arial;16;" + ("1" if tipo == "sys" else "0"), "parentStyle": False,
                       "left": F - hf + 10, "top": A - ha + 22, "width": 2 * hf - 20, "height": 2 * ha - 28, "text": txt, "wordWrap": True}
                v["subViews"].append(lab); v["nameLabel"] = ref(lab)
            elif tipo in ("dec", "merge"):
                m = {"_type": "BPMNExclusiveGateway", "_id": nid(), "_parent": ref(lane), "documentation": txt or "Unión", "id": ident,
                     "gatewayDirection": "diverging" if tipo == "dec" else "converging"}
                v = {"_type": "BPMNGatewayView", "_id": nid(), "_parent": ref(dg), "model": ref(m), "subViews": [], "containerView": ref(lane_v[col]),
                     "lineColor": "#303744", "fillColor": AMARILLO, "fontColor": "#202735", "font": "Arial;16;0", "parentStyle": False,
                     "showShadow": False, "containerChangeable": True, "left": F - hf, "top": A - ha, "width": 2 * hf, "height": 2 * ha}
                etiqueta_nodo(v, m)
            else:
                mt = {"start": "BPMNStartEvent", "end": "BPMNEndEvent", "cin": "BPMNIntermediateCatchEvent", "cout": "BPMNIntermediateThrowEvent"}[tipo]
                m = {"_type": mt, "_id": nid(), "_parent": ref(lane), "documentation": txt or "Fin", "id": ident}
                if tipo in ("cin", "cout"):
                    m["name"] = txt
                    m["eventDefinitions"] = [{"_type": "BPMNLinkEventDefinition", "_id": nid(), "_parent": ref(m), "name": txt}]
                v = {"_type": "BPMNEventView", "_id": nid(), "_parent": ref(dg), "model": ref(m), "subViews": [], "containerView": ref(lane_v[col]),
                     "lineColor": "#303744", "fillColor": "#ffffff", "fontColor": "#202735", "font": "Arial;20;1", "parentStyle": False,
                     "showShadow": False, "containerChangeable": True, "left": F - hf, "top": A - ha, "width": 2 * hf, "height": 2 * ha}
                etiqueta_nodo(v, m)
                if tipo in ("cin", "cout"):
                    if txt.islower():
                        texto(txt, F + hf + 4, A - 14, 24, 24, 20, True, "#202735")
                    if txt.isupper():
                        texto(("Continúa en " if tipo == "cout" else "Viene de ") + txt, F - 70, A + ha + 4, 140, 22, 15, False, "#4a5568", 2)
                elif tipo == "start":
                    texto("Inicio", F - 40, A + ha + 4, 80, 22, 15, False, "#4a5568", 2)
                elif tipo == "end" and txt:
                    texto(txt, F - 40, A + ha + 4, 80, 22, 15, False, "#4a5568", 2)
            lane["ownedElements"].append(m)
            V.append(v); lane_v[col]["containedViews"].append(ref(v))
            nodos[i] = dict(v=v, m=m, F=F, A=A, hf=hf, ha=ha, fila=fila, tipo=tipo, txt=txt)

        # pregunta de cada compuerta: del lado contrario a su salida lateral
        lado = {a: modo[0] for (a, z, modo, g) in tr["e"] if modo[0] in "rl" and nodos[a]["tipo"] == "dec"}
        for i, nd in nodos.items():
            if nd["tipo"] == "dec":
                lineas = envolver(nd["txt"], 190)
                h = 20 * len(lineas); w = max(medir(l) for l in lineas) + 6
                arriba = lado.get(i, "r") == "r"      # sale hacia abajo → pregunta arriba
                top_t = nd["A"] - 32 - 6 - h if arriba else nd["A"] + 32 + 6
                texto("\n".join(lineas), nd["F"] - w / 2, top_t, w, h, 16, True, "#202735", 2)

        pistas = {}
        def pista(fila, a1, a2):
            usados = pistas.setdefault(fila, [])
            lo, hi = min(a1, a2), max(a1, a2)
            for d in TRACKS:
                f = F0 + fila * STEP + 125 + d
                if all(not (min(hi, b) > max(lo, a) and ff == f) for a, b, ff in usados):
                    usados.append((lo, hi, f)); return f
            raise SystemExit(f"Sin pista libre en {tr['t']} fila {fila}")

        for (a, z, modo, g) in tr["e"]:
            S, Z = nodos[a], nodos[z]
            sF, sA, zF, zA = S["F"], S["A"], Z["F"], Z["A"]
            if modo == "b":
                if abs(sA - zA) < 1:
                    pts = [(sF + S["hf"], sA), (zF - Z["hf"], zA)]
                else:
                    f = pista(S["fila"], sA, zA)
                    pts = [(sF + S["hf"], sA), (f, sA), (f, zA), (zF - Z["hf"], zA)]
            elif modo in ("r", "l"):
                sa = sA + S["ha"] if modo == "r" else sA - S["ha"]
                if abs(sF - zF) < 1:
                    pts = [(sF, sa), (zF, zA - Z["ha"] if zA > sA else zA + Z["ha"])]
                else:   # sale hacia el carril destino y entra por el frente de la tarea
                    pts = [(sF, sa), (sF, zA), (zF - Z["hf"], zA)]
            elif modo == "bL":
                ea = zA - Z["ha"] if zA > sA else zA + Z["ha"]
                pts = [(sF + S["hf"], sA), (zF, sA), (zF, ea)]
            elif modo.startswith("rv:"):
                va = A_C[modo[3:]]
                if abs(va - zA) < 1:
                    sa = sA + S["ha"] if zA > sA else sA - S["ha"]
                    pts = [(sF, sa), (sF, zA), (zF - Z["hf"], zA)]
                else:
                    sa = sA + S["ha"] if va > sA else sA - S["ha"]
                    ea = zA + Z["ha"] if va > zA else zA - Z["ha"]
                    pts = [(sF, sa), (sF, va), (zF, va), (zF, ea)]
            else:
                raise SystemExit(modo)
            flujo = {"_type": "BPMNSequenceFlow", "_id": nid(), "_parent": ref(proc), "source": ref(S["m"]), "target": ref(Z["m"])}
            if g:
                flujo["name"] = g; flujo["condition"] = g
            proc["ownedElements"].append(flujo)
            col = LINEA_SI if g == "Sí" else LINEA_NO if g == "No" else LINEA
            ev = {"_type": "BPMNSequenceFlowView", "_id": nid(), "_parent": ref(dg), "model": ref(flujo), "subViews": [],
                  "lineColor": col, "fontColor": "#202735", "font": "Arial;13;0", "parentStyle": False, "showShadow": False,
                  "head": ref(Z["v"]), "tail": ref(S["v"]), "points": ";".join(f"{x:g}:{y:g}" for x, y in pts)}
            el = {"_type": "EdgeLabelView", "_id": nid(), "_parent": ref(ev), "model": ref(flujo), "visible": False, "font": "Arial;15;0",
                  "parentStyle": False, "left": pts[0][0], "top": pts[0][1], "height": 15, "alpha": 0.5, "distance": 20,
                  "hostEdge": ref(ev), "edgePosition": 1, "text": g}
            ev["subViews"].append(el); ev["nameLabel"] = ref(el)
            V.append(ev)
            if g:
                (x1, y1), (x2, y2) = pts[0], pts[1]
                if abs(y1 - y2) < 1:     # sale hacia adelante
                    texto(g, x1 + 6, y1 - 26, 40, 22, 17, True, col)
                else:                    # sale hacia arriba o abajo
                    texto(g, x1 + 8, (y1 + 4) if y2 > y1 else (y1 - 26), 40, 22, 17, True, col)

        texto(tr["nota"], X0, ptop + alto + 10, ANCHO, 50, 18, False, "#33415c")
        top = ptop + alto + 110

    json.dump(proyecto, open(salida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("listo:", salida, "ancho", ANCHO + 2 * X0, "alto", top)

if __name__ == "__main__":
    main(sys.argv[1])
