"""Dibuja la maqueta de la nota de venta (figura 1 del enunciado de Sofía), en blanco y negro y tamaño carta.

Uso: python3 maqueta_nota_venta.py <salida.png>
Los datos son de ejemplo: lo que se copia es la disposición, no los números ni los nombres.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

F = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-"
def fuente(n, negrita=False): return ImageFont.truetype(F + ("Bold.ttf" if negrita else "Regular.ttf"), n)

W, H, M = 1700, 2200, 130          # carta a 200 ppp, márgenes de 1,65 cm
img = Image.new("L", (W, H), 255)
d = ImageDraw.Draw(img)
N = 0                               # negro
def texto(x, y, t, n=30, b=False, ancla="la"): d.text((x, y), t, fill=N, font=fuente(n, b), anchor=ancla)
def caja(x0, y0, x1, y1, w=3): d.rectangle((x0, y0, x1, y1), outline=N, width=w)

# Encabezado: negocio a la izquierda, recuadro del documento a la derecha
texto(M, M, "SGCP · Gestión comercial porcino", 38, True)
texto(M, M + 58, "Negocio:Direccion (appsettings.json)", 26)
texto(M, M + 96, "Negocio:Telefono (appsettings.json)", 26)
caja(1060, M - 10, W - M, M + 190, 4)
texto((1060 + W - M) // 2, M + 10, "NOTA DE VENTA", 44, True, "ma")
texto((1060 + W - M) // 2, M + 78, "N.º NV-000001", 34, True, "ma")
texto((1060 + W - M) // 2, M + 130, "14/12/2026 10:30 (hora de Bolivia)", 24, False, "ma")
texto(W // 2, M + 240, "Documento sin valor fiscal. No reemplaza a la factura.", 28, True, "ma")

# Datos del cliente
y = M + 310
caja(M, y, W - M, y + 230)
for i, (k, v) in enumerate([("Señor(es):", "Restaurante El Fogón"), ("NIT/CI:", "S/N"), ("Dirección:", "—"),
                            ("Pedido:", "PED-001"), ("Entregado el:", "14/12/2026 09:50")]):
    fila, col = divmod(i, 2) if i < 4 else (2, 0)
    x = M + 30 + col * 720
    texto(x, y + 25 + fila * 68, k, 28, True)
    texto(x + 230, y + 25 + fila * 68, v, 28)

# Detalle
y += 290
cols = [("Cant.", 170, "ra"), ("Unidad", 190, "la"), ("Concepto", 610, "la"), ("P. unit.", 230, "ra"), ("Subtotal", 240, "ra")]
filas = [("5,000", "kg", "Costilla de cerdo", "40,00", "200,00"),
         ("1", "servicio", "Corte en cubos", "15,00", "15,00")]
alto = 70
x = M
bordes = [M]
for _, w, _ in cols: x += w; bordes.append(x)
d.rectangle((M, y, bordes[-1], y + alto), fill=225, outline=N, width=3)
for r in range(len(filas) + 1):
    caja(M, y + r * alto, bordes[-1], y + (r + 1) * alto)
for b in bordes: d.line((b, y, b, y + alto * (len(filas) + 1)), fill=N, width=3)
def celda(i, t, yy, negrita=False):
    nombre, w, a = cols[i]
    xx = bordes[i] + 18 if a == "la" else bordes[i + 1] - 18
    texto(xx, yy + alto // 2, t, 27, negrita, a[0] + "m")
for i, (nombre, _, _) in enumerate(cols): celda(i, nombre, y, True)
for r, fila in enumerate(filas):
    for i, t in enumerate(fila): celda(i, t, y + (r + 1) * alto)

# Totales
y += alto * (len(filas) + 1) + 40
texto(bordes[-1], y, "TOTAL Bs 215,00", 36, True, "ra")
texto(M, y + 75, "Son: DOSCIENTOS QUINCE 00/100 BOLIVIANOS", 30, True)
texto(M, y + 130, "Pagado a la fecha: Bs 100,00", 28)
texto(M, y + 175, "Saldo: Bs 115,00", 28, True)

# Firmas
y = H - M - 260
for x0 in (M + 60, W // 2 + 120):
    d.line((x0, y, x0 + 520, y), fill=N, width=3)
texto(M + 60 + 260, y + 18, "Entregué conforme", 28, False, "ma")
texto(W // 2 + 120 + 260, y + 18, "Recibí conforme", 28, False, "ma")
texto(W // 2, H - M - 40, "Maqueta con datos de ejemplo · SGCP", 22, False, "ma")

img.save(sys.argv[1] if len(sys.argv) > 1 else "Maqueta_Nota_Venta_SGCP.png", dpi=(200, 200))
