"""Arma 05_Feria/Animacion_SGCP_Feria.html: un solo archivo, sin internet.

Embebe three.js (r162) y el logo del sistema dentro del HTML, porque Chrome no
deja cargar módulos ni texturas WebGL desde file:// si están en archivos sueltos.

Uso: python3 -I armar.py
"""
import base64
import io
import re
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).resolve().parent
SALIDA = AQUI.parent / "Animacion_SGCP_Feria.html"


def three_como_objeto():
    js = (AQUI / "three.module.min.js").read_text(encoding="utf-8")
    m = re.search(r"export\{([^}]*)\};?\s*$", js)
    if not m:
        raise SystemExit("No encontré el export final de three.module.min.js")
    pares = []
    for item in m.group(1).split(","):
        partes = item.strip().split(" as ")
        local, nombre = (partes[0], partes[1]) if len(partes) == 2 else (partes[0], partes[0])
        pares.append(f"{nombre}:{local}")
    cuerpo = js[: m.start()]
    return "const THREE=(()=>{" + cuerpo + "\nreturn{" + ",".join(pares) + "};})();"


def logo_data_uri():
    """Logo oficial circular (JPEG con fondo negro): se recorta el círculo con borde suave."""
    from PIL import ImageDraw

    im = Image.open(AQUI / "logo_sgcp_circular.jpeg").convert("RGB")
    gris = im.convert("L").point(lambda v: 255 if v > 45 else 0)
    x0, y0, x1, y1 = gris.getbbox()
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    r = min(x1 - x0, y1 - y0) / 2 - 2
    caja = (round(cx - r), round(cy - r), round(cx + r), round(cy + r))
    im = im.crop(caja).resize((1024, 1024), Image.LANCZOS)
    k = 4
    mascara = Image.new("L", (1024 * k, 1024 * k), 0)
    ImageDraw.Draw(mascara).ellipse((0, 0, 1024 * k - 1, 1024 * k - 1), fill=255)
    im.putalpha(mascara.resize((1024, 1024), Image.LANCZOS))
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def main():
    html = (AQUI / "animacion.src.html").read_text(encoding="utf-8")
    assert html.count("/*__THREE__*/") == 1 and html.count('"__LOGO__"') == 1
    html = html.replace("/*__THREE__*/", three_como_objeto())
    html = html.replace('"__LOGO__"', '"' + logo_data_uri() + '"')
    SALIDA.write_text(html, encoding="utf-8")
    print(f"{SALIDA} ({SALIDA.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
