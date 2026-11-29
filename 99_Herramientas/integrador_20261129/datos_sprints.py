"""Reúne la evidencia real de ejecución del SGCP: PR de GitHub y commits de main de los cuatro repositorios.

Uso: python3 datos_sprints.py <carpeta_con_los_4_clones> <salida.json>
Necesita `gh` autenticado. No guarda correos: cada autor se traduce a su integrante.
"""
import json, re, subprocess, sys
from pathlib import Path

BASE = Path(sys.argv[1]); SALIDA = sys.argv[2]
REPOS = ["SGCPapi", "SGCPuiweb", "SGCPuimovil", "SGCPdocumentacion"]
# Usuario de GitHub o nombre de autor de git → (parte, integrante)
INTEGRANTES = {
    "SuperGenio56": "P1", "Dario Haziel Tambo Parra": "P1",
    "sebaxtianmur89": "P2", "Candombe .": "P2",
    "sof1345": "P3", "Sofia Cuellar Roca": "P3",
    "VictorManrique01": "P4",
}

def sprint_de(titulo, fecha):
    m = re.search(r"Sprints? (\d)", titulo) or re.search(r"\bS(\d)-P\d", titulo)
    if m: return int(m.group(1))
    if re.search(r"^v\.?0\.|^v1\.", titulo): return 1
    if fecha < "2026-11-07": return 1  # commits iniciales de los repositorios, antes de la entrega del Sprint 1
    # Sin sprint en el título: el Sprint 5 empezó el 25 nov con la revisión integral.
    return 5 if fecha >= "2026-11-24" else 4

prs = []
for r in REPOS:
    salida = subprocess.run(["gh", "pr", "list", "--state", "all", "--limit", "300", "--json",
                             "number,title,author,createdAt,mergedAt,state,mergedBy"], cwd=BASE / r,
                            capture_output=True, text=True, check=True).stdout
    for x in json.loads(salida):
        fecha = (x["mergedAt"] or x["createdAt"])[:10]
        prs.append({"repo": r, "numero": x["number"], "titulo": x["title"], "sprint": sprint_de(x["title"], fecha),
                    "autor": INTEGRANTES[x["author"]["login"]], "creado": x["createdAt"][:10],
                    "fusionado": (x["mergedAt"] or "")[:10],
                    "fusiono": INTEGRANTES.get((x.get("mergedBy") or {}).get("login", ""), ""),
                    "estado": {"MERGED": "Fusionado", "OPEN": "Abierto", "CLOSED": "Cerrado"}[x["state"]]})
commits = []
for r in REPOS:
    log = subprocess.run(["git", "log", "origin/main", "--no-merges", "--date=short", "--format=%h%x1f%ad%x1f%an%x1f%s"],
                         cwd=BASE / r, capture_output=True, text=True, check=True).stdout
    for linea in log.splitlines():
        h, fecha, autor, asunto = linea.split("\x1f")
        commits.append({"repo": r, "hash": h, "fecha": fecha, "autor": INTEGRANTES[autor], "asunto": asunto,
                        "sprint": sprint_de(asunto, fecha)})
json.dump({"prs": sorted(prs, key=lambda x: (x["fusionado"] or "9", x["repo"], x["numero"])),
           "commits": sorted(commits, key=lambda x: (x["fecha"], x["repo"]))}, open(SALIDA, "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(len(prs), "PR y", len(commits), "commits")
