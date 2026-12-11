"""Maqueta del tablero comercial del SGCP (pendiente 6 de la revisión del 11 dic 2026).

Uso: python3 maqueta_tablero.py <salida.png>
Dibuja con Pillow, con los colores de SGCPuiweb (wwwroot/css/site.css). Los números son de ejemplo:
sirven para mostrar la disposición, no son datos del sistema.
"""
import math, sys
from PIL import Image, ImageDraw, ImageFont

ESC = 2  # se dibuja al doble y se guarda así, para que se lea bien impreso
W, H = 1600, 1090
# Liberation Sans y Serif: equivalentes libres de Arial y de la fuente serif de los títulos de la web
def fuente(t, negrita=False, serif=False):
    familia = "liberation-serif-fonts/LiberationSerif" if serif else "liberation-sans-fonts/LiberationSans"
    return ImageFont.truetype(f"/usr/share/fonts/{familia}-{'Bold' if negrita else 'Regular'}.ttf", t * ESC)

TINTA, SUAVE, GRIS = "#102e28", "#2f4640", "#69776f"
PAPEL, BLANCO, LINEA = "#f5f1e7", "#fffefa", "#d8d4c9"
VERDE, VERDE_OSC, SALVIA, SALVIA_SUAVE = "#174b3e", "#0f3b31", "#8daa94", "#e6ece3"
ARCILLA, PELIGRO, AVISO = "#b86643", "#a83a38", "#8a5a12"
AZUL = "#3d6f8e"

im = Image.new("RGB", (W * ESC, H * ESC), PAPEL)
d = ImageDraw.Draw(im)
def S(*v): return [x * ESC for x in v]
def rect(x, y, w, h, fondo, borde=None, r=11, ancho=1):
    d.rounded_rectangle(S(x, y, x + w, y + h), r * ESC, fill=fondo, outline=borde, width=ancho * ESC)
def texto(x, y, t, f, c=TINTA, ancla="la"):
    d.text(S(x, y), t, font=f, fill=c, anchor=ancla)
def ancho(t, f): return d.textlength(t, font=f) / ESC
def bs(v): return "Bs " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

# ---------- barra lateral ----------
d.rectangle(S(0, 0, 250, H), fill=VERDE_OSC)
rect(24, 26, 44, 44, ARCILLA, r=10)
texto(46, 48, "S", fuente(22, True, True), BLANCO, "mm")
texto(80, 30, "SGCP", fuente(20, True, True), BLANCO)
texto(80, 56, "Chanchería · SCZ", fuente(11), SALVIA)
texto(24, 104, "ESPACIO DE TRABAJO", fuente(10, True), SALVIA)
menu = [("Tablero", True), ("Clientes", False), ("Productos", False), ("Cotizaciones", False), ("Pedidos", False),
        ("Almacén y cámaras", False), ("Producción", False)]
y = 126
for nombre, activo in menu:
    if activo: rect(14, y - 6, 222, 34, VERDE, r=8)
    d.ellipse(S(30, y + 5, 40, y + 15), fill=ARCILLA if activo else SALVIA)
    texto(52, y + 1, nombre, fuente(14, activo), BLANCO if activo else "#dfe8e2")
    y += 40
texto(24, y + 12, "COBRANZA", fuente(10, True), SALVIA); y += 34
for nombre in ["Pagos y señas", "Seguimiento de cobros"]:
    d.ellipse(S(30, y + 5, 40, y + 15), fill=SALVIA); texto(52, y + 1, nombre, fuente(14), "#dfe8e2"); y += 40
texto(24, y + 12, "TRANSPORTE Y ENTREGAS", fuente(10, True), SALVIA); y += 34
for nombre in ["Rutas", "Entregas"]:
    d.ellipse(S(30, y + 5, 40, y + 15), fill=SALVIA); texto(52, y + 1, nombre, fuente(14), "#dfe8e2"); y += 40
texto(24, y + 12, "CONSULTAS", fuente(10, True), SALVIA); y += 34
for nombre in ["Reportes", "Auditoría", "Papelera"]:
    d.ellipse(S(30, y + 5, 40, y + 15), fill=SALVIA); texto(52, y + 1, nombre, fuente(14), "#dfe8e2"); y += 40
rect(14, H - 70, 222, 52, VERDE, r=10)
texto(30, H - 60, "Propietario", fuente(13, True), BLANCO)
texto(30, H - 40, "Sesión iniciada", fuente(11), SALVIA)

# ---------- encabezado ----------
X0 = 280
texto(X0, 26, "PANORAMA COMERCIAL", fuente(11, True), ARCILLA)
texto(X0, 44, "Tablero del día", fuente(30, True, True))
texto(X0, 88, "Viernes 11 de diciembre de 2026 · cifras en hora de Bolivia (UTC-4)", fuente(13), GRIS)
fx = 1180
texto(fx, 30, "Desde", fuente(11, True), SUAVE); rect(fx, 48, 130, 36, BLANCO, LINEA, 8); texto(fx + 12, 58, "01/12/2026", fuente(13))
texto(fx + 145, 30, "Hasta", fuente(11, True), SUAVE); rect(fx + 145, 48, 130, 36, BLANCO, LINEA, 8); texto(fx + 157, 58, "11/12/2026", fuente(13))
rect(fx + 290, 48, 96, 36, VERDE, r=8); texto(fx + 338, 66, "Aplicar", fuente(13, True), BLANCO, "mm")

# ---------- tarjetas principales ----------
def tarjeta(x, y, w, h, etiqueta, valor, nota, color, chips=()):
    rect(x, y, w, h, BLANCO, LINEA)
    d.rectangle(S(x, y + 14, x + 4, y + h - 14), fill=color)
    texto(x + 20, y + 16, etiqueta, fuente(13, True), SUAVE)
    texto(x + 20, y + 40, valor, fuente(27, True, True), color)
    texto(x + 20, y + 82, nota, fuente(11), GRIS)
    cx = x + 20
    for c, fondo, tinta in chips:
        tw = ancho(c, fuente(10, True)) + 16
        rect(cx, y + h - 34, tw, 22, fondo, r=6); texto(cx + 8, y + h - 29, c, fuente(10, True), tinta); cx += tw + 6

Y1, CW, GAP = 122, 312, 16
tarjeta(X0, Y1, CW, 150, "Cobrado hoy", bs(8450), "Pagos y señas recibidos hoy, sin anulados", VERDE,
        [("Efectivo 5.200", SALVIA_SUAVE, VERDE), ("QR 2.150", SALVIA_SUAVE, VERDE), ("Transf. 1.100", SALVIA_SUAVE, VERDE)])
tarjeta(X0 + (CW + GAP), Y1, CW, 150, "Vendido hoy", bs(9870), "Cargos de 12 pedidos confirmados hoy", AZUL,
        [("Local 7", "#e3edf3", AZUL), ("A domicilio 5", "#e3edf3", AZUL)])
tarjeta(X0 + 2 * (CW + GAP), Y1, CW, 150, "Por cobrar", bs(23640.50), "Saldo de 18 clientes · 5 con atraso", ARCILLA,
        [("Vencido " + "6.120", "#f6e6dd", ARCILLA)])
tarjeta(X0 + 3 * (CW + GAP), Y1, CW, 150, "Señas de hoy", bs(1300), "Incluidas en Cobrado · 4 señas", AVISO,
        [("2 por resolver", "#f4ead6", AVISO)])

# ---------- indicadores operativos ----------
Y2, SW = 290, 230
pequenas = [("Pedidos para hoy", "15", "3 sin preparar", TINTA), ("Entregas pendientes", "3", "En 2 rutas activas", AZUL),
            ("Entregas observadas", "1", "Cliente ausente", PELIGRO), ("Lotes bloqueados", "2", "1 por frío, 1 sanitario", PELIGRO),
            ("Stock disponible", "1.284 kg", "38 lotes en 4 cámaras", VERDE)]
sw = (W - X0 - 24 - 4 * 14) / 5
for i, (e, v, n, c) in enumerate(pequenas):
    x = X0 + i * (sw + 14)
    rect(x, Y2, sw, 88, BLANCO, LINEA)
    texto(x + 16, Y2 + 12, e, fuente(12, True), SUAVE)
    texto(x + 16, Y2 + 32, v, fuente(22, True, True), c)
    texto(x + 16, Y2 + 64, n, fuente(11), GRIS)

# ---------- gráfico cobrado vs vendido ----------
Y3, GW, GH = 396, 860, 360
rect(X0, Y3, GW, GH, BLANCO, LINEA)
texto(X0 + 20, Y3 + 16, "Cobrado y vendido por día", fuente(15, True))
texto(X0 + 20, Y3 + 40, "Del 12 nov al 11 dic · Bs por día", fuente(11), GRIS)
lx = X0 + GW - 250
d.rectangle(S(lx, Y3 + 22, lx + 14, Y3 + 34), fill=SALVIA); texto(lx + 20, Y3 + 20, "Cobrado", fuente(12), SUAVE)
d.line(S(lx + 100, Y3 + 28, lx + 124, Y3 + 28), fill=ARCILLA, width=3 * ESC); texto(lx + 130, Y3 + 20, "Vendido", fuente(12), SUAVE)
gx0, gy0, gx1, gy1 = X0 + 70, Y3 + 74, X0 + GW - 24, Y3 + GH - 46
tope = 14000
for k in range(0, tope + 1, 3500):
    yy = gy1 - (gy1 - gy0) * k / tope
    d.line(S(gx0, yy, gx1, yy), fill="#ece8de", width=ESC)
    texto(gx0 - 10, yy, f"{k:,}".replace(",", "."), fuente(10), GRIS, "rm")
import datetime
INICIO = datetime.date(2026, 11, 12)
# Montos de ejemplo de lunes a sábado; el domingo queda en cero (sin atención)
base_c = [5200, 6100, 4800, 7300, 8900, 6400, 7100, 5600, 8200, 9400, 4100, 5900, 6800, 7600, 6200, 10100, 4600,
          6600, 7200, 8100, 5800, 11200, 5000, 7900, 8450, 6300]
base_v = [6100, 6500, 5900, 8100, 9600, 7200, 7400, 6900, 9100, 10400, 5200, 6700, 7300, 8200, 7400, 11800, 5600,
          7300, 8000, 9100, 6800, 12900, 6100, 8600, 9870, 7000]
cobrado, vendido = [], []
for i in range(30):
    if (INICIO + datetime.timedelta(i)).weekday() == 6: cobrado.append(0); vendido.append(0)
    else: cobrado.append(base_c.pop(0)); vendido.append(base_v.pop(0))
cobrado[-1], vendido[-1] = 8450, 9870  # hoy: coincide con las tarjetas
n = len(cobrado); paso = (gx1 - gx0) / n
pts = []
for i, (c, v) in enumerate(zip(cobrado, vendido)):
    bx = gx0 + i * paso + paso * 0.18
    by = gy1 - (gy1 - gy0) * c / tope
    d.rectangle(S(bx, by, bx + paso * 0.64, gy1), fill=VERDE if i == n - 1 else SALVIA)
    pts.append((gx0 + i * paso + paso / 2, gy1 - (gy1 - gy0) * v / tope))
d.line([(x * ESC, y * ESC) for x, y in pts], fill=ARCILLA, width=3 * ESC, joint="curve")
for x, y in pts: d.ellipse(S(x - 3, y - 3, x + 3, y + 3), fill=ARCILLA)
for i, dia in [(0, "12 nov"), (7, "19 nov"), (14, "26 nov"), (21, "3 dic"), (29, "11 dic")]:
    texto(gx0 + i * paso + paso / 2, gy1 + 10, dia, fuente(10), GRIS, "ma")
texto(X0 + 20, Y3 + GH - 22, "Los días en cero son domingos sin atención. La barra oscura es hoy.", fuente(10), GRIS)

# ---------- dona de pedidos por estado ----------
DX, DW = X0 + GW + 16, W - (X0 + GW + 16) - 24
rect(DX, Y3, DW, GH, BLANCO, LINEA)
texto(DX + 20, Y3 + 16, "Pedidos por estado", fuente(15, True))
texto(DX + 20, Y3 + 40, "Del 1 al 11 dic · 96 pedidos", fuente(11), GRIS)
estados = [("Confirmado", 14, AZUL), ("En preparación", 9, AVISO), ("Despachado", 6, SALVIA), ("Entregado", 61, VERDE),
           ("Cancelado", 6, PELIGRO)]
cx, cy, r1, r2 = DX + 120, Y3 + 200, 92, 56
total = sum(e[1] for e in estados); a = -90
for nombre, v, c in estados:
    b = a + 360 * v / total
    d.pieslice(S(cx - r1, cy - r1, cx + r1, cy + r1), a, b, fill=c, outline=BLANCO, width=2 * ESC)
    a = b
d.ellipse(S(cx - r2, cy - r2, cx + r2, cy + r2), fill=BLANCO)
texto(cx, cy - 10, "96", fuente(24, True, True), TINTA, "mm"); texto(cx, cy + 16, "pedidos", fuente(11), GRIS, "mm")
ly = Y3 + 120
for nombre, v, c in estados:
    d.rounded_rectangle(S(DX + 244, ly + 2, DX + 256, ly + 14), 3 * ESC, fill=c)
    texto(DX + 264, ly, nombre, fuente(12), SUAVE); texto(DX + DW - 20, ly, str(v), fuente(12, True), TINTA, "ra")
    ly += 30

# ---------- fila inferior ----------
Y4, BH = Y3 + GH + 16, H - (Y3 + GH + 16) - 60
c1 = 500; c2 = 380; c3 = W - X0 - 24 - c1 - c2 - 32
# Clientes con mayor saldo
rect(X0, Y4, c1, BH, BLANCO, LINEA)
texto(X0 + 20, Y4 + 16, "Clientes con mayor saldo", fuente(15, True))
texto(X0 + c1 - 20, Y4 + 20, "Ver cobranza →", fuente(11, True), VERDE, "ra")
cab = Y4 + 50
d.line(S(X0 + 16, cab + 22, X0 + c1 - 16, cab + 22), fill=LINEA, width=ESC)
for tx, t, al in [(X0 + 20, "Cliente", "la"), (X0 + 330, "Saldo", "ra"), (X0 + c1 - 20, "Atraso", "ra")]:
    texto(tx, cab, t, fuente(11, True), GRIS, al)
filas = [("Chicharronería (ejemplo 1)", 4820.00, "12 días", PELIGRO), ("Restaurante (ejemplo 2)", 3950.50, "6 días", AVISO),
         ("Carnicería de mercado (ejemplo 3)", 3410.00, "Al día", VERDE), ("Pensión (ejemplo 4)", 2780.00, "3 días", AVISO),
         ("Revendedor (ejemplo 5)", 2115.00, "Al día", VERDE)]
fy = cab + 34
for nom, saldo, atraso, c in filas:
    texto(X0 + 20, fy, nom, fuente(12), TINTA)
    texto(X0 + 330, fy, bs(saldo), fuente(12, True), TINTA, "ra")
    tw = ancho(atraso, fuente(10, True)) + 14
    rect(X0 + c1 - 20 - tw, fy - 2, tw, 20, {PELIGRO: "#f4dfde", AVISO: "#f4ead6", VERDE: SALVIA_SUAVE}[c], r=6)
    texto(X0 + c1 - 20 - tw / 2, fy + 8, atraso, fuente(10, True), c, "mm")
    fy += 34
# Entregas del día por repartidor
EX = X0 + c1 + 16
rect(EX, Y4, c2, BH, BLANCO, LINEA)
texto(EX + 20, Y4 + 16, "Entregas de hoy por repartidor", fuente(15, True))
rep = [("Repartidor A", 5, 1, 0), ("Repartidor B", 3, 2, 1), ("Repartidor C", 4, 0, 0)]
by = Y4 + 62; escala = (c2 - 170) / 7
for nom, ok, pend, mal in rep:
    texto(EX + 20, by + 4, nom, fuente(12), SUAVE)
    x = EX + 130
    for v, c in [(ok, VERDE), (pend, SALVIA), (mal, PELIGRO)]:
        if v: d.rectangle(S(x, by, x + v * escala, by + 22), fill=c); x += v * escala
    texto(x + 8, by + 4, str(ok + pend + mal), fuente(12, True), TINTA)
    by += 44
lx = EX + 20
for t, c in [("Entregada", VERDE), ("Pendiente", SALVIA), ("Observada", PELIGRO)]:
    d.rectangle(S(lx, by + 10, lx + 12, by + 22), fill=c); texto(lx + 18, by + 8, t, fuente(11), SUAVE); lx += 105
# Alertas
AX = EX + c2 + 16
rect(AX, Y4, c3, BH, BLANCO, LINEA)
texto(AX + 20, Y4 + 16, "Alertas de inventario y frío", fuente(15, True))
alertas = [(PELIGRO, "Cámara 2 fuera de rango", "6,8 °C a las 14:10 · 3 lotes bloqueados"),
           (AVISO, "Lote por vencer", "Costilla · vence en 2 días · 18 kg"),
           (PELIGRO, "Lote vencido con stock", "Panceta · venció ayer · quedan 6 kg"),
           (VERDE, "Cámara 1 al 72 %", "1.150 de 1.600 kg ocupados")]
ay = Y4 + 54
for c, t, s in alertas:
    d.ellipse(S(AX + 20, ay + 4, AX + 30, ay + 14), fill=c)
    texto(AX + 40, ay, t, fuente(12, True), TINTA); texto(AX + 40, ay + 20, s, fuente(11), GRIS)
    ay += 48

# ---------- pie: definiciones ----------
texto(X0, H - 46, "Cobrado: pagos y señas no anulados recibidos en el día (en el local o al entregar).  Vendido: cargos de pedidos confirmados en el día.",
      fuente(11), SUAVE)
texto(X0, H - 28, "Por cobrar: cargos no anulados menos pagos aplicados.  Cada bloque se muestra solo si el perfil tiene el permiso de consulta.  MAQUETA: los números son de ejemplo.",
      fuente(11), SUAVE)

im.save(sys.argv[1], optimize=True)
print("Maqueta guardada en", sys.argv[1], im.size)
