"""Prepara las figuras del informe final impreso (carta vertical, área útil 6,5 × 8,3 pulgadas con su título).

Uso: python3 preparar_figuras.py <carpeta_de_capturas> <carpeta_de_salida>
- Los diagramas salen de los PDF de StarUML en 02_Ingenieria_de_Software/PDFDiagramas (y BPM_Vertical), se recortan al
  contenido y se giran 90° si así se imprimen más grandes. Quedan a 300 ppp del tamaño impreso real.
- Los diagramas de patrones y el DER se toman de sus PNG.
- Las capturas de la web (tomadas con datos de prueba) se recortan sin la barra del navegador.
Al final imprime, por figura, el factor de reducción y el tamaño de letra impreso aproximado.
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw
Image.MAX_IMAGE_PIXELS = None

RAIZ = Path(__file__).resolve().parents[2]
PDF = RAIZ / "02_Ingenieria_de_Software" / "PDFDiagramas"
PAT = RAIZ / "02_Ingenieria_de_Software" / "Patrones de diseño"
CAPTURAS, SALIDA = Path(sys.argv[1]), Path(sys.argv[2])
SALIDA.mkdir(parents=True, exist_ok=True)
ANCHO, ALTO, DPI = 6.5, 8.3, 300          # pulgadas útiles y resolución de impresión

def recortar(im, margen=20):
    fondo = Image.new(im.mode, im.size, (255, 255, 255) if im.mode == "RGB" else 255)
    caja = ImageChops.difference(im, fondo).getbbox()
    if not caja: return im
    x0, y0, x1, y1 = caja
    return im.crop((max(0, x0 - margen), max(0, y0 - margen), min(im.width, x1 + margen), min(im.height, y1 + margen)))

def encajar(im, ancho=ANCHO, alto=ALTO, girar=True):
    """Devuelve la imagen a 300 ppp del tamaño impreso, girada si así queda más grande, y la escala respecto del original."""
    w, h = im.size
    normal = min(ancho / w, alto / h)
    girada = min(ancho / h, alto / w) if girar else 0
    if girada > normal * 1.08:
        im, escala = im.rotate(90, expand=True), girada
    else:
        escala = normal
    px = (round(im.width * escala * DPI), round(im.height * escala * DPI))
    return im.resize(px, Image.LANCZOS) if px[0] < im.width else im, escala, girada > normal * 1.08

def desde_pdf(pdf, nombre, ancho=ANCHO, alto=ALTO, letra_pt=13.4):
    with tempfile.TemporaryDirectory() as t:
        # Se rasteriza a una resolución que deja la figura impresa a 300 ppp como mínimo.
        ancho_pt = float(subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout.split("Page size:")[1].split()[0])
        alto_pt = float(subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout.split("Page size:")[1].split()[2])
        escala = max(min(ancho * 72 / ancho_pt, alto * 72 / alto_pt), min(ancho * 72 / alto_pt, alto * 72 / ancho_pt))
        r = max(40, round(DPI * escala * 1.15))
        subprocess.run(["pdftoppm", "-r", str(r), "-png", "-singlefile", str(pdf), f"{t}/x"], check=True)
        im = recortar(Image.open(f"{t}/x.png").convert("RGB"))
    im, _, girada = encajar(im, ancho, alto)
    im.save(SALIDA / f"{nombre}.png", dpi=(DPI, DPI), optimize=True)
    letra = letra_pt * (im.width / DPI * 72) / ((alto_pt if girada else ancho_pt) * (im.width / im.width))
    impreso = (im.width / DPI * 72) / (alto_pt if girada else ancho_pt)
    print(f"{nombre:<28} {'girada' if girada else 'vertical':<8} reducción {impreso:5.2f}  letra impresa ≈ {letra_pt * impreso:4.1f} pt")

def desde_png(origen, nombre, ancho=ANCHO, alto=ALTO, girar=True):
    im = recortar(Image.open(origen).convert("RGB"))
    im, escala, girada = encajar(im, ancho, alto, girar)
    im.save(SALIDA / f"{nombre}.png", dpi=(DPI, DPI), optimize=True)
    print(f"{nombre:<28} {'girada' if girada else 'vertical':<8}")

def partir_tramo(im, k, r):
    """Quita el espacio vacío a la derecha del contenido del pool y, si el tramo sigue muy ancho, lo parte en dos
    mitades, una debajo de la otra; la de abajo repite a la izquierda la franja con los nombres de los carriles."""
    gris = im.convert("L").point(lambda v: 255 if v < 200 else 0)
    def tinta_col(x, y0=0, y1=None): return gris.crop((x, y0, x + 1, y1 or im.height)).histogram()[255]
    largas = [x for x in range(round(150 * k)) if tinta_col(x) > im.height * 0.5]
    if not largas: return im
    linea = max(largas)
    # Alto del pool = el trazo continuo más largo de esa línea; así la franja no lleva el título ni la nota.
    y0 = y1 = mejor0 = mejor1 = 0
    for y in range(im.height + 1):
        if y < im.height and gris.getpixel((linea, y)):
            if y1 != y: y0 = y
            y1 = y + 1
            if y1 - y0 > mejor1 - mejor0: mejor0, mejor1 = y0, y1
    y0, y1 = mejor0, mejor1
    # Columnas con contenido: más tinta que la que dejan solas las líneas horizontales de los carriles.
    cols = [tinta_col(x) for x in range(im.width)]
    base = max(set(cols[linea + 10:]), key=cols[linea + 10:].count)
    borde = next((x for x in range(im.width - 1, im.width // 2, -1) if cols[x] > im.height * 0.5), im.width)
    derecha = max((x for x in range(linea + 10, borde - round(5 * k)) if cols[x] > base + 2), default=borde)
    if borde - derecha > 0.12 * im.width:
        color = im.getpixel((linea, (y0 + y1) // 2))
        corte_d = derecha + round(15 * k)
        im = im.crop((0, 0, corte_d + round(5 * k), im.height))
        ImageDraw.Draw(im).line((corte_d, y0, corte_d, y1 - 1), fill=color, width=max(1, round(0.75 * k)))
        gris = im.convert("L").point(lambda v: 255 if v < 200 else 0)
    if im.width / im.height <= 2.6:
        return im
    # Corte en la columna con menos tinta cerca del medio, para no partir una tarea.
    medio = im.width // 2
    tinta = {x: tinta_col(x) for x in range(int(medio * 0.85), int(medio * 1.15))}
    corte = min(tinta, key=lambda x: (tinta[x], abs(x - medio)))
    # Los nombres de los carriles pueden pasar la línea; la franja sigue hasta 10 columnas seguidas sin texto.
    base = min(tinta_col(x, y0, y1) for x in range(linea + 3, linea + round(100 * k)))
    izq = next((x for x in range(linea + 3, linea + round(100 * k))
                if all(tinta_col(x + d, y0, y1) <= base for d in range(round(10 * k)))), linea + 3)
    arriba, abajo = im.crop((0, 0, corte, im.height)), im.crop((corte, 0, im.width, im.height))
    hueco = round(0.35 * r)
    lienzo = Image.new("RGB", (max(arriba.width, izq + abajo.width), arriba.height * 2 + hueco), "white")
    lienzo.paste(arriba, (0, 0))
    lienzo.paste(im.crop((0, y0, izq, y1)), (0, arriba.height + hueco + y0))
    lienzo.paste(abajo, (izq, arriba.height + hueco))
    return lienzo

def tramos_bpmn(pdf, nombre, partir=False, r=200):
    """Corta el BPMN en sus tramos (cada uno empieza con un título «0N · …») y deja un PNG por tramo, girado a la hoja.
    Si el tramo es muy ancho se parte en dos mitades, una debajo de la otra; la de abajo repite a la izquierda los nombres
    de los carriles (la franja hasta la última línea vertical larga del borde izquierdo). Guarda los títulos de los tramos en <nombre>.json para el informe."""
    texto = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], capture_output=True, text=True).stdout
    palabras = [(float(a), float(b), float(c), t) for a, b, c, t in
                re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="[\d.]+">([^<]*)</word>', texto)]
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout.split("Page size:")[1].split()
    ancho_pt, alto_pt = float(info[0]), float(info[2])
    # Títulos de tramo: «0N» seguido de «·» en la misma línea.
    cabezas = [(x0, y0) for i, (x0, y0, x1, t) in enumerate(palabras)
               if re.fullmatch(r"0\d", t) and i + 1 < len(palabras) and palabras[i + 1][3] == "·"]
    xs, ys = sorted({x for x, _ in cabezas}), sorted({y for _, y in cabezas})
    titulos = []
    for n, (x0, y0) in enumerate(sorted(cabezas, key=lambda c: (c[1] > ys[0] + 1 and len(xs) > 1, c[1], c[0])), 1):
        sx, sy = [x for x in xs if x > x0], [y for y in ys if y > y0]
        caja = (x0 - 25, y0 - 12, (sx[0] - 25) if sx else ancho_pt, (sy[0] - 15) if sy else alto_pt)
        linea = " ".join(t for a, b, c, t in palabras if abs(b - y0) < 2 and caja[0] <= a < caja[2])
        titulos.append(re.sub(r"\s*\(RN?F.*$", "", linea).strip())
        with tempfile.TemporaryDirectory() as t:
            k = r / 72
            subprocess.run(["pdftoppm", "-r", str(r), "-x", str(round(caja[0] * k)), "-y", str(round(caja[1] * k)),
                            "-W", str(round((caja[2] - caja[0]) * k)), "-H", str(round((caja[3] - caja[1]) * k)),
                            "-png", "-singlefile", str(pdf), f"{t}/x"], check=True)
            im = recortar(Image.open(f"{t}/x.png").convert("RGB"))
        if partir:
            im = partir_tramo(im, k, r)
        im, escala, girada = encajar(im)
        archivo = f"{nombre}_{n:02d}"
        im.save(SALIDA / f"{archivo}.png", dpi=(DPI, DPI), optimize=True)
        print(f"{archivo:<28} {'girada' if girada else 'vertical':<8} letra impresa ≈ {13.4 * escala * r:4.1f} pt  {titulos[-1]}")
    json.dump(titulos, open(SALIDA / f"{nombre}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def captura(origen, nombre, arriba=84):
    if not origen.exists() and (SALIDA / f"{nombre}.png").exists():
        print(f"{nombre:<28} se conserva la captura anterior")
        return
    im = Image.open(origen).convert("RGB")
    im = im.crop((0, arriba, im.width, im.height))
    im.save(SALIDA / f"{nombre}.png", optimize=True)
    print(f"{nombre:<28} captura {im.size}")

def primera_linea(pdf):
    texto = subprocess.run(["pdftotext", "-l", "1", str(pdf), "-"], capture_output=True, text=True).stdout
    return next(l.strip() for l in texto.splitlines() if l.strip())

def anexo_b():
    """Anexo B: todos los diagramas (menos el DER), uno por hoja carta, recortados, girados si así quedan más grandes.
    Deja anexo/B_NN.png y anexo/anexo_b.json con [archivo, título] en el orden del anexo."""
    (SALIDA / "anexo").mkdir(exist_ok=True)
    def cu(pdf):            # «CU03 · Administrar usuarios» → «CU03 Administrar usuarios»
        return primera_linea(pdf).replace(" · ", " ", 1)
    lista = [(PDF / "01_Casos_de_Uso" / "Casos_de_Uso_SGCP.pdf", "Diagrama de casos de uso general"),
             (PDF / "07_Componentes" / "Componentes_SGCP.pdf", "Diagrama de componentes"),
             (PDF / "08_Despliegue" / "Despliegue_SGCP.pdf", "Diagrama de despliegue"),
             (PDF / "10_BPMN_Horizontal" / "BPMN_Actual.pdf", "BPMN del proceso actual (AS-IS), versión horizontal"),
             (PDF / "10_BPMN_Horizontal" / "BPMN_Propuesto.pdf", "BPMN del proceso propuesto (TO-BE), versión horizontal"),
             (RAIZ / "01_Proyecto_de_Sistemas" / "BPM_Vertical" / "Modelo_Actual.pdf", "BPMN del proceso actual (AS-IS), versión vertical"),
             (RAIZ / "01_Proyecto_de_Sistemas" / "BPM_Vertical" / "Modelo_Propuesto.pdf", "BPMN del proceso propuesto (TO-BE), versión vertical"),
             (PDF / "03_Clases" / "Clases_SGCP.pdf", "Diagrama de clases")]
    for carpeta, tipo in [("09_Objetos", "objetos"), ("02_Secuencias", "secuencia"), ("06_Colaboracion", "colaboración"),
                          ("04_Actividades", "actividades")]:
        for f in sorted((PDF / carpeta).glob("CU*.pdf")):
            if tipo == "objetos":
                numero, escenario = primera_linea(f).split(" · ", 1)
                lista.append((f, f"Diagrama de objetos de {numero}: {escenario[0].lower() + escenario[1:]}"))
            else:
                lista.append((f, f"Diagrama de {tipo} de {cu(f)}"))
    for f in sorted((PDF / "05_Estados").glob("*.pdf")):
        clase, campo = re.match(r"(\w+) · (\w+)", primera_linea(f)).groups()
        lista.append((f, f"Diagrama de estados de {clase} ({campo})"))
    indice = []
    for i, (pdf, titulo) in enumerate(lista, 1):
        desde_pdf(pdf, f"anexo/B_{i:02d}", alto=7.7, letra_pt=10.5)
        indice.append([f"anexo/B_{i:02d}.png", titulo])
    json.dump(indice, open(SALIDA / "anexo" / "anexo_b.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    if "--solo-anexo" in sys.argv:
        anexo_b(); sys.exit()
    desde_pdf(PDF / "01_Casos_de_Uso" / "Casos_de_Uso_SGCP.pdf", "F01_casos_de_uso", letra_pt=12.6)
    desde_pdf(PDF / "07_Componentes" / "Componentes_SGCP.pdf", "F02_componentes", alto=4.0)
    desde_pdf(PDF / "08_Despliegue" / "Despliegue_SGCP.pdf", "F03_despliegue", alto=4.0)
    tramos_bpmn(PDF / "10_BPMN_Horizontal" / "BPMN_Propuesto.pdf", "F05_bpmn_propuesto", partir=True)
    desde_pdf(PDF / "03_Clases" / "Clases_SGCP.pdf", "F06_clases")
    desde_pdf(PDF / "02_Secuencias" / "CU09_Secuencia.pdf", "F08_secuencia_cu09")
    desde_pdf(PDF / "05_Estados" / "02_Pedido_Comercial_Estados.pdf", "F09_estados_pedido", alto=2.5)
    for origen, nombre in [("Patrones creacionales/Diagramas/02_Builder_CRM.png", "P1_builder"),
                           ("Patrones creacionales/Diagramas/01_Factory_Method_CRM.png", "P2_factory_method"),
                           ("Patrones de comportamiento/Diagramas/03_strategy.png", "P3_strategy"),
                           ("Patrones de comportamiento/Diagramas/01_command.png", "P4_command"),
                           ("Patrones de comportamiento/Diagramas/02_state.png", "P5_state"),
                           ("Patrones estructurales/Diagramas/01_adapter.png", "P6_adapter"),
                           ("Patrones estructurales/Diagramas/02_facade.png", "P7_facade")]:
        desde_png(PAT / origen, nombre, alto=4.2, girar=False)
    for origen, nombre in [("01_resumen.png", "C1_resumen"), ("07_cotizaciones.png", "C2_cotizaciones"),
                           ("05_pedido_detalle.png", "C3_pedido"), ("03_cobranza.png", "C4_cobranza"),
                           ("06_auditoria.png", "C5_auditoria")]:
        captura(CAPTURAS / origen, nombre)
    anexo_b()
