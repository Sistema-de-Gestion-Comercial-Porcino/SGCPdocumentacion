"""Anexa al Excel de gestión de sprints (entregable 4) las hojas «Perfil» y «Requerimientos» del
«Formato Proyecto - SGCC Actualizado.xlsx», con su formato, como hojas 6 y 7. Corre después de excel_sprints.py.

Uso: python3 anexar_formato.py <Formato Proyecto - SGCC Actualizado.xlsx> <Gestion_Sprints_SGCP.xlsx>
Es idempotente: si las hojas ya están, las reemplaza por la versión actual del formato.
"""
import os, subprocess, sys, time
import uno
from com.sun.star.beans import PropertyValue

FORMATO, EXCEL = (os.path.abspath(x) for x in sys.argv[1:3])
HOJAS = [("Perfil", "6 Perfil"), ("Requerimientos", "7 Requerimientos")]
DESCRIPCION = [
    "6 Perfil: perfil del proyecto del formato de la materia (justificación, alcances, restricciones, equipo, planificación y herramientas).",
    "7 Requerimientos: Product Backlog (actores, requerimientos funcionales y no funcionales con su parámetro de aceptación) y Sprint Backlog de cada sprint."]

def prop(n, v):
    p = PropertyValue(); p.Name = n; p.Value = v; return p

puerto = "2094"
proc = subprocess.Popen(["soffice", "--headless", "--invisible", "--norestore", "--nologo",
                         f"--accept=socket,host=localhost,port={puerto};urp;"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
local = uno.getComponentContext()
resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
for _ in range(60):
    try:
        ctx = resolver.resolve(f"uno:socket,host=localhost,port={puerto};urp;StarOffice.ComponentContext"); break
    except Exception:
        time.sleep(0.5)
desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
abrir = lambda ruta: desktop.loadComponentFromURL(uno.systemPathToFileUrl(ruta), "_blank", 0, (prop("Hidden", True),))
origen, destino = abrir(FORMATO), abrir(EXCEL)
try:
    hojas = destino.Sheets
    for nombre_origen, nombre_destino in HOJAS:
        if hojas.hasByName(nombre_destino):
            hojas.removeByName(nombre_destino)
        if not origen.Sheets.hasByName(nombre_origen):
            raise SystemExit(f"El formato no tiene la hoja «{nombre_origen}»")
        pos = hojas.importSheet(origen, nombre_origen, hojas.Count)
        hojas.getByIndex(pos).Name = nombre_destino

    # Resumen: la lista «Hojas» suma las dos nuevas debajo de las cinco anteriores.
    r = hojas.getByName("Resumen")
    fila = next(i for i in range(30, 80) if r.getCellByPosition(0, i).getString() == "Hojas") + 1
    ultima = next(i for i in range(fila, fila + 20) if r.getCellByPosition(0, i).getString().startswith("5 Control"))
    for i, texto in enumerate(DESCRIPCION, start=1):
        celda = r.getCellByPosition(0, ultima + i)
        r.copyRange(celda.CellAddress, r.getCellByPosition(0, ultima).getRangeAddress())
        celda.setString(texto)

    destino.calculateAll()
    destino.CurrentController.setActiveSheet(r)
    destino.storeToURL(uno.systemPathToFileUrl(EXCEL), (prop("FilterName", "Calc MS Excel 2007 XML"),))
    print("Hojas:", ", ".join(hojas.ElementNames))
finally:
    origen.close(True); destino.close(True)
    try:
        desktop.terminate()
    except Exception:
        pass
    proc.wait(timeout=30)
