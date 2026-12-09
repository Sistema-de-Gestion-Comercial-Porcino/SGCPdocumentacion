"""BPM vertical propuesto del SGCP: un carril por perfil real del sistema.

El sistema no es un actor: sus pasos («En SGCP: …», en verde) van dentro del carril de quien los dispara.
Genera el .mdj con toda la geometría (figuras, flechas ortogonales y textos) para que render_mdj lo dibuje
sin StarUML. Uso: python3 bpm_vertical_sgcp.py <salida.mdj>
"""
import base64, itertools, json, os, sys

# ---------------------------------------------------------------- carriles (perfiles del sistema)
CARRILES = [  # (nombre, claves de sub-columna)
    ("Comprador", ["C"]),
    ("Ventas", ["V"]),
    ("Finanzas", ["F", "F2"]),
    ("Propietario", ["P"]),
    ("Superadministrador", ["S"]),
    ("Administrador", ["A"]),
    ("Producción", ["PR", "PR2"]),
    ("Almacén", ["AL", "AL2"]),
    ("Repartidor", ["R"]),
]
SLOT = 440                      # ancho de cada sub-columna
X0 = 70                         # borde izquierdo
CX, LANE_OF = {}, {}
x = X0
for nombre, slots in CARRILES:
    for s in slots:
        CX[s] = x + SLOT / 2
        LANE_OF[s] = nombre
        x += SLOT
ANCHO = x - X0
BOX_W, BOX_H, ROW = 280, 100, 190      # caja de acción y paso vertical entre filas
GAP_TRACKS = (120, 135, 150, 165)      # y relativas a la fila para las pistas horizontales (hueco entre filas)

AZUL, VERDE, AMARILLO = "#f1f5fb", "#def1e6", "#fff0c2"
LINEA, LINEA_SI, LINEA_NO = "#344252", "#216247", "#944829"

# ---------------------------------------------------------------- tramos
# Nodo: (id, columna, fila, tipo, texto). Tipos: start, end, act, sys, dec, merge, cin/cout (conector con letra).
# Flecha: (origen, destino, modo, guarda). Modos: b = sale por abajo; r/l = sale por el lado;
# bL = baja por su columna y entra por el lado del destino; rv:COL = sale por el lado, baja por COL y entra por el lado.
TRAMOS = [
 dict(t="00 · ACCESO, USUARIOS Y PARÁMETROS DEL NEGOCIO", rf="RF-12, RF-13, RF-10, RF-04, RF-02, RF-03",
  n=[("ini","S",0,"start","Inicio"),
     ("login","S",1,"act","Iniciar sesión con usuario y contraseña (todos los perfiles ingresan igual)"),
     ("valida","S",2,"sys","En SGCP: validar clave cifrada, estado y permisos; bloquear la cuenta al 5.º intento fallido"),
     ("ok","S",3,"dec","¿Acceso válido?"),
     ("desbloq","A",3,"act","Pedir desbloqueo o restablecer la contraseña; no se opera"),
     ("finAcc","A",4,"end",""),
     ("menu","S",4,"sys","En SGCP: abrir sesión de 8 h y mostrar el menú según el perfil"),
     ("usuarios","S",5,"act","Crear usuarios y asignar sus responsabilidades (perfiles)"),
     ("guardaU","S",6,"sys","En SGCP: guardar el usuario con clave cifrada; los permisos rigen desde su próximo ingreso"),
     ("catalogo","A",7,"act","Registrar clientes, clasificaciones, productos y transportes"),
     ("validaCat","A",8,"sys","En SGCP: validar datos y duplicados; código, unidad y presentación por producto"),
     ("precio","P",9,"act","Definir el costo de referencia y el precio de venta de cada producto"),
     ("vigencia","P",10,"sys","En SGCP: abrir la vigencia, cerrar la anterior y calcular el margen"),
     ("margen","P",11,"dec","¿Margen aceptable?"),
     ("ajusta","F",11,"act","Revisar el costo o el precio de venta con el propietario"),
     ("ca","F",12,"cout","a"), ("ca2","P",9,"cin","a"),
     ("A1","P",12,"cout","A")],
  e=[("ini","login","b",""),("login","valida","b",""),("valida","ok","b",""),("ok","menu","b","Sí"),("ok","desbloq","r","No"),
     ("desbloq","finAcc","b",""),("menu","usuarios","b",""),("usuarios","guardaU","b",""),("guardaU","catalogo","b",""),
     ("catalogo","validaCat","b",""),("validaCat","precio","b",""),("precio","vigencia","b",""),("vigencia","margen","b",""),
     ("margen","A1","b","Sí"),("margen","ajusta","l","No"),("ajusta","ca","b",""),("ca2","precio","r","")],
  nota="El superadministrador crea las cuentas; el administrador mantiene los datos base. Solo el propietario y finanzas cambian costos y precios: los pedidos ya confirmados conservan el precio acordado."),
 dict(t="01 · SOLICITUD, COTIZACIÓN Y PEDIDO", rf="RF-01, RF-03, RF-10, RF-20",
  n=[("A2","C",0,"cin","A"),
     ("solicita","C",1,"act","Solicitar productos por el portal, WhatsApp o en el local"),
     ("cotiza","V",2,"act","Elegir o registrar al cliente y armar la cotización"),
     ("borrador","V",3,"sys","En SGCP: tomar el precio vigente, calcular total y margen; guardar BORRADOR (COT-n)"),
     ("presenta","V",4,"act","Presentar la cotización al cliente"),
     ("presentada","V",5,"sys","En SGCP: marcar PRESENTADA con su fecha de vigencia"),
     ("acepta","C",6,"dec","¿Acepta la cotización?"),
     ("rechazo","V",6,"act","Registrar el rechazo con su motivo o preparar una nueva versión"),
     ("finRech","F",6,"end",""),
     ("aceptada","C",7,"sys","En SGCP: registrar ACEPTADA (desde el portal o por ventas)"),
     ("confirma","V",8,"act","Confirmar el pedido con fecha comprometida y condición de pago"),
     ("pedido","V",9,"sys","En SGCP: crear PED-n desde la cotización (Builder); congelar precio y costo; un cargo por producto"),
     ("servicio","V",10,"dec","¿Hay un servicio acordado (faeneo, porcionado)?"),
     ("cargoS","V",11,"act","Registrar el cargo de servicio aparte del de productos"),
     ("sumaS","V",12,"sys","En SGCP: sumar el cargo de servicio al saldo del pedido"),
     ("B1","V",13,"cout","B")],
  e=[("A2","solicita","b",""),("solicita","cotiza","b",""),("cotiza","borrador","b",""),("borrador","presenta","b",""),
     ("presenta","presentada","b",""),("presentada","acepta","b",""),("acepta","aceptada","b","Sí"),("acepta","rechazo","r","No"),
     ("rechazo","finRech","r",""),("aceptada","confirma","b",""),("confirma","pedido","b",""),("pedido","servicio","b",""),
     ("servicio","cargoS","b","Sí"),("servicio","B1","rv:F","No"),("cargoS","sumaS","b",""),("sumaS","B1","b","")],
  nota="La cotización solo pasa a pedido si fue aceptada y sigue vigente. El precio y el costo quedan congelados en el pedido: si mañana cambia el precio, el pedido de hoy no cambia."),
 dict(t="02 · STOCK, SANIDAD Y PRODUCCIÓN", rf="RF-04, RF-17, RF-18",
  n=[("B2","AL",0,"cin","B"),
     ("porPreparar","AL",1,"act","Revisar los pedidos por preparar"),
     ("disponible","AL",2,"sys","En SGCP: calcular disponible = físico APTO − reservado, por producto"),
     ("alcanza","AL",3,"dec","¿Alcanza el stock?"),
     ("C1","AL",4,"cout","C"),
     ("planifica","PR",3,"act","Planificar la orden (faeneo o fabricación) con sus previsiones"),
     ("op","PR",4,"sys","En SGCP: crear OP-n PLANIFICADA; las previsiones no suman stock"),
     ("faeneo","PR",5,"dec","¿Es faeneo?"),
     ("consumo","PR2",5,"act","Registrar el consumo de insumos aptos del stock"),
     ("descuenta","PR2",6,"sys","En SGCP: descontar el insumo de su existencia (irreversible)"),
     ("sanidad","PR",6,"act","Registrar el animal y su control sanitario previo al faeneo"),
     ("control","PR",7,"sys","En SGCP: guardar el control; si es rechazado, bloquear el animal y abrir una incidencia"),
     ("apto","PR",8,"dec","¿Animal apto?"),
     ("incidencia","A",8,"act","Resolver la incidencia con lo decidido; el animal sigue bloqueado"),
     ("finInc","A",9,"end",""),
     ("faena","PR",9,"act","Iniciar la orden; faenar y despostar"),
     ("confirmaOP","PR",10,"act","Confirmar la orden con un lote por cada producto obtenido"),
     ("lotes","PR",11,"sys","En SGCP: registrar el fin real y crear los lotes (Factory Method)"),
     ("pesa","AL",12,"act","Pesar cada lote: bruto, tara y neto"),
     ("pesaje","AL",13,"sys","En SGCP: validar unidad y tara; un solo pesaje por lote"),
     ("entrada","AL",14,"act","Confirmar la entrada física con su ubicación"),
     ("stock","AL",15,"sys","En SGCP: sumar la existencia APTA y registrar el movimiento"),
     ("frio","AL",16,"act","Registrar la temperatura de la cámara y su evaluación"),
     ("fuera","AL",17,"dec","¿Temperatura fuera de rango?"),
     ("bloquea","AL2",17,"sys","En SGCP: bloquear los lotes desde la hora de la falla y abrir incidencias"),
     ("finFrio","AL2",18,"end",""),
     ("C2","AL",18,"cout","C")],
  e=[("B2","porPreparar","b",""),("porPreparar","disponible","b",""),("disponible","alcanza","b",""),("alcanza","C1","b","Sí"),
     ("alcanza","planifica","l","No"),("planifica","op","b",""),("op","faeneo","b",""),("faeneo","sanidad","b","Sí"),
     ("faeneo","consumo","r","No"),("consumo","descuenta","b",""),("descuenta","confirmaOP","bL",""),("sanidad","control","b",""),
     ("control","apto","b",""),("apto","faena","b","Sí"),("apto","incidencia","l","No"),("incidencia","finInc","b",""),
     ("faena","confirmaOP","b",""),("confirmaOP","lotes","b",""),("lotes","pesa","b",""),("pesa","pesaje","b",""),
     ("pesaje","entrada","b",""),("entrada","stock","b",""),("stock","frio","b",""),("frio","fuera","b",""),
     ("fuera","C2","b","No"),("fuera","bloquea","r","Sí"),("bloquea","finFrio","b","")],
  nota="El pesaje no sube el stock: recién la entrada física lo hace. Un lote también puede llegar de un proveedor (recibir lote externo) y sigue el mismo pesaje y entrada. Lo bloqueado no se reserva ni se despacha."),
 dict(t="03 · RESERVA, CONDICIÓN DE PAGO Y SEÑA", rf="RF-04, RF-05, RF-19",
  n=[("C3","AL",0,"cin","C"),
     ("reserva","AL",1,"act","Reservar la cantidad de cada línea del pedido"),
     ("reservada","AL",2,"sys","En SGCP: aceptar solo stock APTO disponible; marcar la línea RESERVADA"),
     ("condicion","F",3,"act","Registrar la condición acordada: contado o crédito con monto y vencimiento"),
     ("validaCond","F",4,"sys","En SGCP: validar que el crédito no supere el saldo y venza después de hoy"),
     ("sena","C",5,"dec","¿Deja una seña?"),
     ("registraSena","F",6,"act","Registrar la seña con su referencia y medio, y aplicarla a un cargo"),
     ("aplicaSena","F",7,"sys","En SGCP: guardar la seña como pago; baja el saldo solo al aplicarla, una única vez"),
     ("D1","V",8,"cout","D")],
  e=[("C3","reserva","b",""),("reserva","reservada","b",""),("reservada","condicion","b",""),("condicion","validaCond","b",""),
     ("validaCond","sena","b",""),("sena","registraSena","r","Sí"),("sena","D1","bL","No"),("registraSena","aplicaSena","b",""),
     ("aplicaSena","D1","b","")],
  nota="Sin condición de pago registrada no se despacha. Si la operación se cancela, la seña se resuelve con un acuerdo registrado (devolver o retener): el sistema no mueve dinero por su cuenta."),
 dict(t="04 · PREPARACIÓN, DESPACHO Y RECEPCIÓN", rf="RF-07, RF-08, RF-14, RF-17, RNF-01",
  n=[("D2","A",0,"cin","D"),
     ("ruta","A",1,"act","Registrar el transporte y planificar la ruta con su responsable"),
     ("rutaOk","A",2,"sys","En SGCP: crear RUT-n PLANIFICADA; solo con transportes activos"),
     ("prepara","V",3,"act","Preparar la entrega: a domicilio (con ruta) o retiro en el local"),
     ("preparada","V",4,"sys","En SGCP: exigir la reserva completa; una sola entrega por pedido"),
     ("despacha","V",5,"act","Despachar la entrega"),
     ("autoriza","V",6,"sys","En SGCP: autorizar según la condición (Strategy): contado pagado o crédito vigente"),
     ("habilitado","V",7,"dec","¿Despacho autorizado?"),
     ("cobra","F",7,"act","Cobrar el saldo pendiente o ajustar el crédito"),
     ("cb","F",8,"cout","b"), ("cb2","V",5,"cin","b"),
     ("despachada","V",8,"sys","En SGCP: descontar stock y consumir reservas; entrega DESPACHADA y ruta EN REPARTO"),
     ("descarga","R",9,"act","Descargar la entrega en la app y salir a repartir"),
     ("frioT","R",10,"act","Registrar la temperatura del transporte"),
     ("recibe","R",11,"act","Registrar la recepción: receptor, peso, conformidad y fotos"),
     ("offline","R",12,"sys","En SGCP (app): guardar la captura en el teléfono si no hay señal y enviarla al volver"),
     ("sincroniza","R",13,"sys","En SGCP: validar clave única y versión; registrar la recepción una sola vez"),
     ("conforme","C",14,"dec","¿Recepción conforme?"),
     ("observa","V",14,"act","Resolver la observación: aceptar, descontar o anular el cargo"),
     ("observada","V",15,"sys","En SGCP: entrega OBSERVADA con su resolución registrada"),
     ("entregada","C",15,"sys","En SGCP: entrega ENTREGADA; habilitar la constancia en PDF"),
     ("E1","C",16,"cout","E"), ("E2","V",16,"cout","E")],
  e=[("D2","ruta","b",""),("ruta","rutaOk","b",""),("rutaOk","prepara","b",""),("prepara","preparada","b",""),
     ("preparada","despacha","b",""),("despacha","autoriza","b",""),("autoriza","habilitado","b",""),
     ("habilitado","despachada","b","Sí"),("habilitado","cobra","r","No"),("cobra","cb","b",""),("cb2","despacha","r",""),
     ("despachada","descarga","b",""),("descarga","frioT","b",""),("frioT","recibe","b",""),("recibe","offline","b",""),
     ("offline","sincroniza","b",""),("sincroniza","conforme","b",""),("conforme","entregada","b","Sí"),
     ("conforme","observa","r","No"),("observa","observada","b",""),("entregada","E1","b",""),("observada","E2","b","")],
  nota="La app solo muestra las entregas asignadas y descargadas. Si una captura llega dos veces se guarda una sola; si la entrega cambió mientras tanto, queda en conflicto y la revisa el administrador. Entregar no cobra."),
 dict(t="05 · SALDO, COBRANZA Y SEGUIMIENTO", rf="RF-05, RF-06, RF-19, RF-20",
  n=[("E3","F",0,"cin","E"),
     ("saldo","F",1,"act","Consultar el saldo por cliente y concepto"),
     ("calcula","F",2,"sys","En SGCP: saldo = cargos − pagos aplicados no anulados"),
     ("queda","F",3,"dec","¿Queda saldo?"),
     ("cierra","F2",3,"sys","En SGCP: cerrar el seguimiento; el pedido queda saldado"),
     ("F1","F2",4,"cout","F"),
     ("gestion","F",4,"act","Registrar la gestión de cobro y la próxima fecha"),
     ("guardaG","F",5,"sys","En SGCP: guardar la gestión en el seguimiento y en la auditoría"),
     ("paga","C",6,"dec","¿Paga?"),
     ("cc","C",7,"cout","c"), ("cc2","F",4,"cin","c"),
     ("pago","F",7,"act","Registrar el pago y repartirlo entre los cargos"),
     ("recalcula","F",8,"sys","En SGCP: validar referencia única y saldo de cada cargo; recalcular el saldo"),
     ("cd","F",9,"cout","d"), ("cd2","F",1,"cin","d")],
  e=[("E3","saldo","b",""),("saldo","calcula","b",""),("calcula","queda","b",""),("queda","gestion","b","Sí"),
     ("queda","cierra","r","No"),("cierra","F1","b",""),("gestion","guardaG","b",""),("guardaG","paga","b",""),
     ("paga","pago","rv:F","Sí"),("paga","cc","b","No"),("cc2","gestion","r",""),("pago","recalcula","b",""),
     ("recalcula","cd","b",""),("cd2","saldo","r","")],
  nota="Un pago equivocado no se borra: se anula con su motivo y queda en el historial. Una promesa de pago no cancela la deuda; el seguimiento se cierra solo cuando el pedido queda sin saldo."),
 dict(t="06 · REPORTES Y AUDITORÍA", rf="RF-15, RNF-06",
  n=[("F2c","P",0,"cin","F"),
     ("reporte","P",1,"act","Elegir el reporte y sus filtros (fechas, cliente, producto, estado)"),
     ("alcance","P",2,"sys","En SGCP: aplicar el alcance del perfil (el comprador solo ve lo suyo) y consultar"),
     ("exporta","P",3,"dec","¿Exportar?"),
     ("archivo","S",3,"sys","En SGCP: generar el PDF o el Excel (Facade de reportes)"),
     ("une","S",4,"merge",""),
     ("auditoria","S",5,"act","Revisar la auditoría por usuario, operación y fecha"),
     ("fin","S",6,"end","Fin")],
  e=[("F2c","reporte","b",""),("reporte","alcance","b",""),("alcance","exporta","b",""),("exporta","archivo","r","Sí"),
     ("exporta","une","bL","No"),("archivo","une","b",""),("une","auditoria","b",""),("auditoria","fin","b","")],
  nota="Todos los perfiles consultan reportes según sus permisos. Nada se borra: se desactiva, se anula con motivo o se crea una versión nueva, y la auditoría registra quién hizo cada operación."),
]

from PIL import ImageFont
_F = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 16)
def medir(t):
    return _F.getlength(t)
def envolver(t, ancho):
    lineas, actual = [], ""
    for p in t.split():
        prueba = (actual + " " + p).strip()
        if actual and medir(prueba) > ancho:
            lineas.append(actual); actual = p
        else:
            actual = prueba
    return lineas + [actual]

# ---------------------------------------------------------------- utilidades de modelo StarUML
_n = itertools.count(1)
def nid():
    return base64.b64encode(b"SGCPbpm" + next(_n).to_bytes(5, "big")).decode()
def ref(o):
    return {"$ref": o["_id"]}

def main(salida):
    proyecto = {"_type": "Project", "_id": nid(), "name": "BPM propuesto — SGCP", "ownedElements": [], "documentVersion": 1}
    act = {"_type": "UMLActivity", "_id": nid(), "_parent": ref(proyecto), "name": "BPM propuesto — SGCP", "ownedElements": [],
           "documentation": "BPM vertical propuesto del SGCP. Un carril por perfil del sistema; los pasos del sistema (en verde) van en el carril de quien los dispara.",
           "nodes": [], "edges": [], "groups": []}
    proyecto["ownedElements"].append(act)
    dg = {"_type": "UMLActivityDiagram", "_id": nid(), "_parent": ref(act), "name": "BPM propuesto — SGCP", "defaultDiagram": True, "ownedViews": []}
    act["ownedElements"].append(dg)
    V = dg["ownedViews"]

    def texto(t, left, top, w, h, tam, bold=False, color="#202735"):
        v = {"_type": "UMLTextView", "_id": nid(), "_parent": ref(dg), "lineColor": "#303744", "fontColor": color,
             "font": f"Arial;{tam};{1 if bold else 0}", "parentStyle": False, "showShadow": False,
             "left": left, "top": top, "width": w, "height": h, "text": t, "wordWrap": True}
        V.append(v); return v

    # encabezado
    texto("BPM propuesto — Sistema de Gestión Comercial Porcino (SGCP)", X0, 25, ANCHO, 45, 30, True)
    texto("Lectura de arriba hacia abajo, del tramo 00 al 06. Cada columna es un perfil del sistema; el SGCP no es un actor.", X0, 85, ANCHO, 30, 21)
    texto("Verde: lo que hace el SGCP (registra, valida o calcula). Celeste: lo que hace la persona. Amarillo: decisión.", X0, 120, ANCHO, 30, 21)
    texto("Círculo con letra: el flujo sigue en el círculo de la misma letra. Mayúscula: pasa al tramo siguiente. Minúscula: regresa dentro del mismo tramo.", X0, 155, ANCHO, 30, 21)

    # posiciones verticales de los tramos
    top = 300
    for tr in TRAMOS:
        filas = max(n[2] for n in tr["n"]) + 1
        tr["top"] = top
        tr["rows0"] = top + 130                # y de la fila 0
        tr["alto"] = 130 + filas * ROW + 110
        top += tr["alto"] + 40
    fondo = top

    # carriles
    carril_m, carril_v = {}, {}
    x = X0
    for nombre, slots in CARRILES:
        w = SLOT * len(slots)
        pm = {"_type": "UMLActivityPartition", "_id": nid(), "_parent": ref(act), "name": nombre, "nodes": []}
        act["groups"].append(pm)
        lv = {"_type": "UMLSwimlaneView", "_id": nid(), "_parent": ref(dg), "model": ref(pm), "subViews": [], "containedViews": [],
              "lineColor": "#303744", "fillColor": "#f2f5f9", "fontColor": "#202735", "font": "Arial;22;1", "parentStyle": False,
              "showShadow": False, "left": x, "top": 220, "width": w, "height": fondo - 220, "isVertical": True}
        lab = {"_type": "LabelView", "_id": nid(), "_parent": ref(lv), "lineColor": "#303744", "fillColor": "#f2f5f9", "fontColor": "#202735",
               "font": "Arial;22;1", "parentStyle": True, "left": x, "top": 232, "width": w, "height": 26, "text": nombre, "verticalAlignment": 3}
        lv["subViews"].append(lab); lv["nameLabel"] = ref(lab)
        V.append(lv); carril_m[nombre] = pm; carril_v[nombre] = lv
        x += w

    conectores = {}
    def conector(letra):
        if letra not in conectores:
            c = {"_type": "UMLActivityEdgeConnector", "_id": nid(), "_parent": ref(act), "name": letra}
            act["nodes"].append(c); conectores[letra] = c
        return conectores[letra]

    vistas = []     # para validar
    for tr in TRAMOS:
        texto(f"{tr['t']}   ({tr['rf']})", X0 + 15, tr["top"] + 15, ANCHO - 30, 40, 26, True, "#1d3557")
        # nombres de carril repetidos en cada tramo para no perderse
        for nombre, slots in CARRILES:
            xl = CX[slots[0]] - SLOT / 2
            texto(nombre, xl + 10, tr["top"] + 62, SLOT * len(slots) - 20, 24, 17, False, "#6b7686")
        nodos = {}
        for (i, col, fila, tipo, txt) in tr["n"]:
            cx = CX[col]; cy = tr["rows0"] + fila * ROW + BOX_H / 2
            carril = LANE_OF[col]
            if tipo in ("act", "sys"):
                w, h = BOX_W, BOX_H
                mm = {"_type": "UMLAction", "_id": nid(), "_parent": ref(carril_m[carril]), "name": txt}
                carril_m[carril]["nodes"].append(mm)
                v = {"_type": "UMLActionView", "_id": nid(), "_parent": ref(dg), "model": ref(mm), "subViews": [],
                     "containerView": ref(carril_v[carril]), "lineColor": "#303744", "fillColor": VERDE if tipo == "sys" else AZUL,
                     "fontColor": "#202735", "font": "Arial;17;0", "parentStyle": False, "showShadow": False, "containerChangeable": True,
                     "left": cx - w / 2, "top": cy - h / 2, "width": w, "height": h, "showProperty": False, "wordWrap": True}
                comp = {"_type": "UMLNameCompartmentView", "_id": nid(), "_parent": ref(v), "model": ref(mm), "subViews": [],
                        "lineColor": "#303744", "fillColor": v["fillColor"], "fontColor": "#202735", "font": "Arial;17;0", "parentStyle": True,
                        "left": cx - w / 2, "top": cy - h / 2, "width": w, "height": h}
                def lab(extra):
                    l = {"_type": "LabelView", "_id": nid(), "_parent": ref(comp), "lineColor": "#303744", "fillColor": v["fillColor"],
                         "fontColor": "#202735", "font": "Arial;17;0", "parentStyle": True}
                    l.update(extra); comp["subViews"].append(l); return l
                st = lab({"visible": False, "height": 17})
                nl = lab({"left": cx - w / 2 + 12, "top": cy - h / 2 + 4, "width": w - 24, "height": h - 8, "text": txt, "wordWrap": True,
                          "font": "Arial;17;" + ("1" if tipo == "sys" else "0")})
                ns = lab({"visible": False, "height": 17, "text": "(from " + carril + ")"})
                pr = lab({"visible": False, "horizontalAlignment": 1, "wordWrap": True})
                comp.update({"stereotypeLabel": ref(st), "nameLabel": ref(nl), "namespaceLabel": ref(ns), "propertyLabel": ref(pr)})
                v["subViews"].append(comp); v["nameCompartment"] = ref(comp)
            elif tipo in ("cin", "cout"):
                w = h = 46
                mm = conector(txt)
                v = {"_type": "UMLActivityEdgeConnectorView", "_id": nid(), "_parent": ref(dg), "model": ref(mm),
                     "containerView": ref(carril_v[carril]), "lineColor": "#303744", "fillColor": "#ffffff", "fontColor": "#202735",
                     "font": "Arial;22;1", "parentStyle": False, "showShadow": False, "left": cx - w / 2, "top": cy - h / 2, "width": w, "height": h}
                # conector de regreso (minúscula): a la izquierda de la caja a la que vuelve
                if tipo == "cin" and txt.islower():
                    cx = cx - BOX_W / 2 - 42
                    v["left"] = cx - w / 2
                if tipo == "cout" and txt.isupper():
                    texto("Continúa en " + txt, cx + 30, cy - 12, 150, 24, 16, False, "#4a5568")
                if tipo == "cin" and txt.isupper():
                    texto("Viene de " + txt, cx + 30, cy - 12, 150, 24, 16, False, "#4a5568")
            else:
                mt = {"start": "UMLInitialNode", "end": "UMLActivityFinalNode", "dec": "UMLDecisionNode", "merge": "UMLMergeNode"}[tipo]
                w = h = 62 if tipo == "dec" else 36
                mm = {"_type": mt, "_id": nid(), "_parent": ref(carril_m[carril]), "name": txt}
                carril_m[carril]["nodes"].append(mm)
                v = {"_type": "UMLControlNodeView", "_id": nid(), "_parent": ref(dg), "model": ref(mm),
                     "containerView": ref(carril_v[carril]), "lineColor": "#303744", "fillColor": AMARILLO if tipo == "dec" else "#f1f5fb",
                     "fontColor": "#202735", "font": "Arial;18;0", "parentStyle": False, "showShadow": False, "containerChangeable": True,
                     "left": cx - w / 2, "top": cy - h / 2, "width": w, "height": h}
            V.append(v)
            carril_v[carril]["containedViews"].append(ref(v))
            nodos[i] = dict(v=v, m=mm, cx=cx, cy=cy, w=v["width"], h=v["height"], col=col, fila=fila, tipo=tipo, txt=txt)
            vistas.append(v)

        # textos de decisión: al lado contrario de la salida lateral
        lado_salida = {}
        for (a, z, modo, g) in tr["e"]:
            if modo[0] in "rl" and nodos[a]["tipo"] == "dec":
                lado_salida[a] = modo[0]
        for i, nd in nodos.items():
            if nd["tipo"] == "dec":
                lado = lado_salida.get(i, "r")
                lineas = envolver(nd["txt"], 150)
                w = max(medir(l) for l in lineas) + 6
                h = 20 * len(lineas)
                left = nd["cx"] - 31 - 6 - w if lado == "r" else nd["cx"] + 31 + 6
                tv = texto("\n".join(lineas), left, nd["cy"] - h / 2 - 22, w, h, 16, True)
                tv["horizontalAlignment"] = 1 if lado == "r" else 0
            if nd["tipo"] == "start":
                texto("Inicio", nd["cx"] + 26, nd["cy"] - 11, 80, 22, 16)
            if nd["tipo"] == "end" and nd["txt"]:
                texto(nd["txt"], nd["cx"] + 26, nd["cy"] - 11, 80, 22, 16)

        # ---------------- rutas ortogonales
        def fila_y(f):
            return tr["rows0"] + f * ROW
        pistas = {}   # (fila del hueco) -> lista de (x1, x2, y)
        def pista(f, x1, x2):
            usados = pistas.setdefault(f, [])
            lo, hi = min(x1, x2), max(x1, x2)
            for dy in GAP_TRACKS:
                y = fila_y(f) + dy
                if all(not (min(hi, b) > max(lo, a) and yy == y) for a, b, yy in usados):
                    usados.append((lo, hi, y)); return y
            raise SystemExit(f"Sin pista libre en {tr['t']} fila {f}")

        for (a, z, modo, g) in tr["e"]:
            A, Z = nodos[a], nodos[z]
            ax, ay, zx, zy = A["cx"], A["cy"], Z["cx"], Z["cy"]
            abajo_a, arriba_z = ay + A["h"] / 2, zy - Z["h"] / 2
            if modo == "b":
                if abs(ax - zx) < 1:
                    pts = [(ax, abajo_a), (zx, arriba_z)]
                else:
                    y = pista(A["fila"], ax, zx)
                    pts = [(ax, abajo_a), (ax, y), (zx, y), (zx, arriba_z)]
            elif modo in ("r", "l"):
                sx = ax + A["w"] / 2 if modo == "r" else ax - A["w"] / 2
                if abs(ay - zy) < 1:
                    ex = zx - Z["w"] / 2 if zx > ax else zx + Z["w"] / 2
                    pts = [(sx, ay), (ex, zy)]
                else:
                    pts = [(sx, ay), (zx, ay), (zx, arriba_z)]
            elif modo == "bL":
                ex = zx - Z["w"] / 2 if zx > ax else zx + Z["w"] / 2
                pts = [(ax, abajo_a), (ax, zy), (ex, zy)]
            elif modo.startswith("rv:") and abs(CX[modo[3:]] - zx) < 1:
                sx = ax + A["w"] / 2 if zx > ax else ax - A["w"] / 2
                pts = [(sx, ay), (zx, ay), (zx, arriba_z)]
            elif modo.startswith("rv:"):
                vx = CX[modo[3:]]
                sx = ax + A["w"] / 2 if vx > ax else ax - A["w"] / 2
                ex = zx + Z["w"] / 2 if vx > zx else zx - Z["w"] / 2
                pts = [(sx, ay), (vx, ay), (vx, zy), (ex, zy)]
            else:
                raise SystemExit("modo " + modo)
            flujo = {"_type": "UMLControlFlow", "_id": nid(), "_parent": ref(act), "source": ref(A["m"]), "target": ref(Z["m"])}
            if g:
                flujo["guard"] = g
            act["edges"].append(flujo)
            col = LINEA_SI if g == "Sí" else LINEA_NO if g == "No" else LINEA
            ev = {"_type": "UMLControlFlowView", "_id": nid(), "_parent": ref(dg), "model": ref(flujo), "subViews": [],
                  "lineColor": col, "fontColor": "#202735", "font": "Arial;13;0", "parentStyle": False, "showShadow": False,
                  "head": ref(Z["v"]), "tail": ref(A["v"]), "lineStyle": 0,
                  "points": ";".join(f"{px:g}:{py:g}" for px, py in pts), "showProperty": False}
            labs = []
            for vis in (False, None, False):
                l = {"_type": "EdgeLabelView", "_id": nid(), "_parent": ref(ev), "model": ref(flujo), "visible": vis, "font": "Arial;13;0",
                     "parentStyle": False, "left": pts[0][0], "top": pts[0][1], "height": 13, "alpha": 1.5707963267948966, "distance": 15,
                     "hostEdge": ref(ev), "edgePosition": 1}
                ev["subViews"].append(l); labs.append(l)
            ev.update({"nameLabel": ref(labs[0]), "stereotypeLabel": ref(labs[1]), "propertyLabel": ref(labs[2])})
            V.append(ev)
            if g:   # rótulo de la guarda junto a la salida
                (x1, y1), (x2, y2) = pts[0], pts[1]
                if abs(x1 - x2) < 1:      # sale hacia abajo
                    texto(g, x1 + 8, y1 + 4, 40, 22, 17, True, col)
                else:                      # sale de lado
                    texto(g, (x1 + 6) if x2 > x1 else (x1 - 34), y1 - 26, 40, 22, 17, True, col)

        texto(tr["nota"], X0 + 20, tr["top"] + tr["alto"] - 95, ANCHO - 40, 60, 18, False, "#33415c")
        # línea separadora del tramo
        texto("", X0, tr["top"] + tr["alto"], ANCHO, 2, 10)

    json.dump(proyecto, open(salida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("listo:", salida, "alto", fondo, "ancho", ANCHO + 2 * X0)

if __name__ == "__main__":
    main(sys.argv[1])
