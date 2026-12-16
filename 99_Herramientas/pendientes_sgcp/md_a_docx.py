"""Convierte el Markdown del enunciado en un .docx con formato APA 7 (sin python-docx: OOXML escrito a mano).

Uso: python3 md_a_docx.py <entrada.md> <salida.docx>
Admite lo que usa enunciado.py: títulos #..####, párrafos, listas «- » y «1. », tablas con «|», bloques ```,
imágenes ![texto](ruta) y, dentro del texto, **negrita**, *cursiva* y `código`.
Portada de estudiante APA con el logo de la universidad, encabezado con número de página, carta vertical y
márgenes de 2,54 cm. El cuerpo va a doble espacio; tablas y código a espacio simple, como permite APA.
"""
import re, sys, zipfile
from pathlib import Path
from xml.sax.saxutils import escape
from PIL import Image

AQUI = Path(__file__).resolve().parent
LOGO = AQUI.parent / "sprint2_20261125" / "logo_univalle.png"
ANCHO = 9360  # twips útiles: 21,59 cm − 2 × 2,54 cm
# Portada y propiedades: otro generador puede cambiarlas después de importar este módulo.
SUBTITULO = "Reparto del trabajo pendiente del Sistema de Gestión Comercial Porcino (SGCP)"
FECHA, FECHA_ISO = "11 de diciembre de 2026", "2026-12-11"
TITULO_META = "Enunciado de pendientes del SGCP"
PESOS = {}  # anchos relativos por primera cabecera, para tablas que no siguen los de tabla()
ALTO_MAX = None  # pulgadas: si se fija, ninguna imagen pasa de ese alto (cabe en la hoja con su título)
SALTO_H1 = False  # True: cada título «## » empieza en hoja nueva
INTEGRANTES = ["Dario Haziel Tambo Parra", "Angel Sebastian Eguez Mur", "Sofia Cuellar Roca", "Victor Manuel Manrique Arancivia"]

def runs(texto, tam=None, base_b=False, base_i=False):
    """**negrita**, *cursiva* y `código` en runs de Word."""
    out = []
    for parte in re.split(r"(`[^`]+`|\*\*[^*]+\*\*|\*[^*]+\*)", texto.replace("\\|", "|")):
        if not parte:
            continue
        b, i, mono = base_b, base_i, False
        if parte.startswith("`"):
            parte, mono = parte[1:-1], True
        elif parte.startswith("**"):
            parte, b = parte[2:-2], True
        elif parte.startswith("*") and len(parte) > 2:
            parte, i = parte[1:-1], True
        rpr = ""
        if mono:
            rpr += '<w:rFonts w:ascii="Courier New" w:hAnsi="Courier New" w:cs="Courier New"/>'
        if b: rpr += "<w:b/>"
        if i: rpr += "<w:i/>"
        t = tam if not mono else (tam - 2 if tam else 20)
        if t: rpr += f'<w:sz w:val="{t}"/><w:szCs w:val="{t}"/>'
        out.append(f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(parte)}</w:t></w:r>')
    return "".join(out)

def p(contenido, estilo=None, jc=None, sangria=None, espacio=None, antes_salto=False, mantener=False):
    ppr = f'<w:pStyle w:val="{estilo}"/>' if estilo else ""
    if mantener: ppr += "<w:keepNext/>"
    if antes_salto: ppr += "<w:pageBreakBefore/>"
    if espacio: ppr += espacio
    if sangria: ppr += sangria
    if jc: ppr += f'<w:jc w:val="{jc}"/>'
    return f"<w:p><w:pPr>{ppr}</w:pPr>{contenido}</w:p>"

SIMPLE = '<w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>'

def tabla(filas, titulo_tabla):
    cab, cuerpo = filas[0], filas[1:]
    n = len(cab)
    pesos = {3: [7, 38, 55], 4: [20, 27, 27, 26], 5: [8, 20, 11, 10, 51], 2: [45, 55]}.get(n, [100 // n] * n)
    if n == 4 and cab[0] == "N.º": pesos = [7, 46, 21, 26]
    if n == 4 and cab[0] == "Integrante": pesos = [37, 21, 21, 21]
    if n == 3 and cab[0] == "Cifra": pesos = [16, 58, 26]
    if n == 5 and cab[0] == "Turno": pesos = [14, 23, 23, 22, 18]
    elegido = PESOS.get(f"{cab[0].strip()}/{n}", PESOS.get(cab[0].strip()))
    if elegido and len(elegido) == n: pesos = elegido
    anchos = [ANCHO * w // sum(pesos) for w in pesos]
    tam = 18 if n >= 4 or "Commits" in titulo_tabla else 20
    borde = '<w:tblBorders>' + "".join(f'<w:{b} w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                                       for b in ("top", "left", "bottom", "right", "insideH", "insideV")) + '</w:tblBorders>'
    xml = [f'<w:tbl><w:tblPr><w:tblW w:w="{ANCHO}" w:type="dxa"/>{borde}<w:tblLayout w:type="fixed"/>'
           f'<w:tblCellMar><w:left w:w="70" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar></w:tblPr>'
           f'<w:tblGrid>' + "".join(f'<w:gridCol w:w="{a}"/>' for a in anchos) + '</w:tblGrid>']
    for k, fila in enumerate([cab] + cuerpo):
        trpr = '<w:trPr><w:tblHeader/><w:cantSplit/></w:trPr>' if k == 0 else '<w:trPr><w:cantSplit/></w:trPr>'
        celdas = []
        for j, c in enumerate(fila):
            sombra = '<w:shd w:val="clear" w:color="auto" w:fill="E7E6E6"/>' if k == 0 else ""
            celdas.append(f'<w:tc><w:tcPr><w:tcW w:w="{anchos[j]}" w:type="dxa"/>{sombra}</w:tcPr>'
                          + p(runs(c.strip(), tam, base_b=(k == 0)), espacio=SIMPLE) + '</w:tc>')
        xml.append(f"<w:tr>{trpr}{''.join(celdas)}</w:tr>")
    xml.append("</w:tbl>")
    return "".join(xml) + p("", espacio=SIMPLE)

def imagen(ruta, rid, idn, ancho_pulg=6.5):
    ancho_px, alto_px = Image.open(ruta).size
    cx = ancho_pulg * 914400
    cy = cx * alto_px / ancho_px
    if ALTO_MAX and cy > ALTO_MAX * 914400:
        cx, cy = cx * ALTO_MAX * 914400 / cy, ALTO_MAX * 914400
    cx, cy = int(cx), int(cy)
    return (f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:docPr id="{idn}" name="Imagen {idn}"/><a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="{idn}" name="img{idn}"/>'
            f'<pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
            f'</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')

def portada(titulo, subtitulo, rid_logo):
    xml = [p(imagen(LOGO, rid_logo, 1).replace(f'cx="{int(6.5*914400)}"', 'cx="1371600"'), jc="center")]
    # El logo se fija a 1,5 pulgadas de ancho
    ancho_px, alto_px = Image.open(LOGO).size
    alto = int(1371600 * alto_px / ancho_px)
    xml[0] = re.sub(r'cy="\d+"', f'cy="{alto}"', xml[0])
    xml += [p("") for _ in range(2)]
    xml.append(p(runs(titulo, base_b=True), jc="center"))
    xml.append(p(runs(subtitulo), jc="center"))
    xml.append(p(""))
    for n in INTEGRANTES:
        xml.append(p(runs(n), jc="center"))
    xml += [p(runs("Universidad del Valle"), jc="center"), p(runs("Ingeniería de Software"), jc="center"),
            p(runs("Docente: Rolando Lara Sánchez"), jc="center"), p(runs(FECHA), jc="center")]
    return "".join(xml)

def convertir(md, base_md):
    lineas = md.splitlines()
    cuerpo, medios, i, figura = [], [], 0, 2
    nueva_hoja = False
    titulo = next(l[2:] for l in lineas if l.startswith("# "))
    subtitulo = next(l for l in lineas[1:] if l.strip() and not l.startswith("#"))
    medios.append(("rIdImg1", LOGO))
    cuerpo.append(portada(titulo, SUBTITULO, "rIdImg1"))
    primero = True
    saltar_sub = True
    while i < len(lineas):
        l = lineas[i]
        if l.startswith("# "):
            i += 1; continue
        if saltar_sub and l.strip() == subtitulo:
            saltar_sub = False; i += 1; continue
        if l.startswith("```"):
            j = i + 1
            while not lineas[j].startswith("```"):
                j += 1
            for c in lineas[i + 1:j]:
                cuerpo.append(p(f'<w:r><w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:sz w:val="17"/></w:rPr>'
                                f'<w:t xml:space="preserve">{escape(c) or " "}</w:t></w:r>',
                                espacio=SIMPLE, sangria='<w:ind w:left="284"/>') .replace("<w:pPr>", '<w:pPr><w:shd w:val="clear" w:color="auto" w:fill="F2F2F2"/>', 1))
            cuerpo.append(p("", espacio=SIMPLE))
            i = j + 1; continue
        if l.startswith("|"):
            filas = []
            while i < len(lineas) and lineas[i].startswith("|"):
                if not re.match(r"^\|(-+\|)+$", lineas[i]):
                    filas.append([c.strip() for c in re.split(r"(?<!\\)\|", lineas[i].strip())[1:-1]])
                i += 1
            titulo_t = re.sub(r"<[^>]+>", "", cuerpo[-1]) if cuerpo else ""
            cuerpo.append(tabla(filas, titulo_t)); continue
        m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", l)
        if m:
            rid = f"rIdImg{figura}"; medios.append((rid, (base_md / m.group(2)).resolve()))
            ancho = re.search(r"\|ancho=([\d.]+)", m.group(1))
            # La imagen se mantiene con lo que sigue solo si es su nota; si no, encadena figuras y deja hojas vacías.
            siguiente = next((x for x in lineas[i + 1:] if x.strip()), "")
            cuerpo.append(p(imagen(medios[-1][1], rid, figura, float(ancho.group(1)) if ancho else 6.5),
                            jc="center", espacio=SIMPLE, mantener=siguiente.startswith("*Nota.*"))); figura += 1
            i += 1; continue
        if l.strip() == "\\nueva_hoja":     # el siguiente título de tabla o figura empieza en hoja nueva
            nueva_hoja = True; i += 1; continue
        if l.strip() == "\\salto":
            cuerpo.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>'); i += 1; continue
        m = re.match(r"^@@INDICE\|(\d)\|(.*)\|(.*)$", l)
        if m:
            sangria = f'<w:ind w:left="{(int(m.group(1)) - 1) * 480}"/>'
            tab = '<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9360"/></w:tabs>'
            cuerpo.append(p(runs(m.group(2)) + f'<w:r><w:tab/><w:t>{escape(m.group(3))}</w:t></w:r>',
                            sangria=sangria, espacio=tab + '<w:spacing w:before="0" w:after="0" w:line="360" w:lineRule="auto"/>'))
            i += 1; continue
        if l.startswith("#### "):
            cuerpo.append(p(runs(l[5:], base_b=True, base_i=True), "Heading3", mantener=True)); i += 1; continue
        if l.startswith("### "):
            cuerpo.append(p(runs(l[4:], base_b=True), "Heading2", mantener=True)); i += 1; continue
        if l.startswith("## "):
            cuerpo.append(p(runs(l[3:], base_b=True), "Heading1", jc="center", antes_salto=primero or SALTO_H1 or l.startswith("## 3") or l.startswith("## 4") or l.startswith("## 5"), mantener=True))
            primero = False; i += 1; continue
        m = re.match(r"^(\d+)\. (.*)", l)
        if m:
            cuerpo.append(p(runs(f"{m.group(1)}. ") + runs(m.group(2)), sangria='<w:ind w:left="720" w:hanging="360"/>')); i += 1; continue
        if l.startswith("- "):
            cuerpo.append(p(runs("• ") + runs(l[2:]), sangria='<w:ind w:left="720" w:hanging="360"/>')); i += 1; continue
        if re.match(r"^\*\*(Tabla|Figura) \d+\*\*$", l.strip()):
            cuerpo.append(p(runs(l.strip()), mantener=True, antes_salto=nueva_hoja, espacio='<w:spacing w:before="240" w:after="0" w:line="480" w:lineRule="auto"/>'))
            nueva_hoja = False; i += 1; continue
        if re.match(r"^\*[^*].*\*$", l.strip()) and cuerpo and ("Tabla" in cuerpo[-1][-200:] or "Figura" in cuerpo[-1][-200:]):
            cuerpo.append(p(runs(l.strip()), mantener=True)); i += 1; continue
        if l.strip():
            sangria = None if l.startswith(("*Figura", "Para:", "Repositorio ", "*Nota.*")) else '<w:ind w:firstLine="720"/>'
            cuerpo.append(p(runs(l), sangria=sangria))
        i += 1
    return "".join(cuerpo), medios

NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"')
ESTILOS = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles {NS}><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"/>
<w:sz w:val="24"/><w:szCs w:val="24"/><w:lang w:val="es-BO"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:before="0" w:after="0" w:line="480" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:jc w:val="center"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:color w:val="000000"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:color w:val="000000"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:outlineLvl w:val="2"/></w:pPr><w:rPr><w:b/><w:i/><w:color w:val="000000"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Header"><w:name w:val="header"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:line="240" w:lineRule="auto"/><w:jc w:val="right"/></w:pPr></w:style>
</w:styles>'''

def escribir(md_ruta, salida):
    md = Path(md_ruta).read_text(encoding="utf-8")
    cuerpo, medios = convertir(md, Path(md_ruta).parent)
    sect = ('<w:sectPr><w:headerReference w:type="default" r:id="rIdHdr"/><w:pgSz w:w="12240" w:h="15840"/>'
            '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="720" w:footer="720" w:gutter="0"/>'
            '</w:sectPr>')
    doc = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {NS}><w:body>{cuerpo}{sect}</w:body></w:document>'
    rels = ['<Relationship Id="rIdSty" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>',
            '<Relationship Id="rIdHdr" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>']
    with zipfile.ZipFile(salida, "w", zipfile.ZIP_DEFLATED) as z:
        for rid, ruta in medios:
            nombre = f"media/{rid}{Path(ruta).suffix.lower()}"
            z.write(ruta, "word/" + nombre)
            rels.append(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="{nombre}"/>')
        z.writestr("[Content_Types].xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
                   '<Default Extension="png" ContentType="image/png"/>'
                   '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                   '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
                   '<Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>'
                   '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>')
        z.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
                   '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>')
        z.writestr("docProps/core.xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
                   'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
                   f'<dc:title>{escape(TITULO_META)}</dc:title><dc:creator>Dario Haziel Tambo Parra</dc:creator><dc:language>es-BO</dc:language>'
                   f'<dcterms:created xsi:type="dcterms:W3CDTF">{FECHA_ISO}T00:00:00Z</dcterms:created></cp:coreProperties>')
        z.writestr("word/_rels/document.xml.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + "".join(rels) + '</Relationships>')
        z.writestr("word/styles.xml", ESTILOS)
        z.writestr("word/header1.xml", f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:hdr {NS}><w:p><w:pPr><w:pStyle w:val="Header"/></w:pPr>'
                   '<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r>'
                   '<w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:hdr>')
        z.writestr("word/document.xml", doc)

if __name__ == "__main__":
    escribir(sys.argv[1], sys.argv[2])
    print("Word escrito en", sys.argv[2])
