"""Prepara las figuras del informe final impreso (carta vertical, área útil 6,5 × 8,3 pulgadas con su título).

Uso: python3 preparar_figuras.py <carpeta_de_capturas> <carpeta_de_salida>
- Los diagramas salen de los PDF de StarUML en 02_Ingenieria_de_Software/PDFDiagramas (y BPM_Vertical), se recortan al
  contenido y se giran 90° si así se imprimen más grandes. Quedan a 300 ppp del tamaño impreso real.
- Los diagramas de patrones y el DER se toman de sus PNG.
- Las capturas de la web (tomadas con datos de prueba) se recortan sin la barra del navegador.
Al final imprime, por figura, el factor de reducción y el tamaño de letra impreso aproximado.
"""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageChops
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

def captura(origen, nombre, arriba=84):
    im = Image.open(origen).convert("RGB")
    im = im.crop((0, arriba, im.width, im.height))
    im.save(SALIDA / f"{nombre}.png", optimize=True)
    print(f"{nombre:<28} captura {im.size}")

if __name__ == "__main__":
    desde_pdf(PDF / "01_Casos_de_Uso" / "Casos_de_Uso_SGCC.pdf", "F01_casos_de_uso", letra_pt=12.6)
    desde_pdf(PDF / "07_Componentes" / "Componentes_SGCC.pdf", "F02_componentes", alto=4.0)
    desde_pdf(PDF / "08_Despliegue" / "Despliegue_SGCC.pdf", "F03_despliegue", alto=4.0)
    desde_pdf(PDF / "10_BPMN_Horizontal" / "BPMN_Actual.pdf", "F04_bpmn_actual")
    desde_pdf(PDF / "10_BPMN_Horizontal" / "BPMN_Propuesto.pdf", "F05_bpmn_propuesto")
    desde_pdf(PDF / "03_Clases" / "Clases_SGCC.pdf", "F06_clases")
    desde_png(RAIZ / "02_Ingenieria_de_Software" / "DER" / "DER_SGCC_0_Vista_general.png", "F07_der_general")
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
