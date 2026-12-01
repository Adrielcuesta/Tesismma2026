# Desacuerdos LLM1 (Incumple/Revisar) -> LLM2 (descarta) en P6-P12, y cuántas trampas rescataría cada filtro.
# Solo lectura: no llama a la API ni modifica nada; escribe un CSV en evaluacion/diagnosticos/p6p12.
import csv, json, os, re, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.getcwd())
from evaluacion.evaluar import norm, _articulo, _ids_secciones_de, pares_trampa

CFG = json.load(open("evaluacion/config_p6p12.json", encoding="utf-8"))
rutas = list(CFG["configuraciones"].values())[0]
leer = lambda r: list(csv.DictReader(open(r, encoding="utf-8-sig", newline=""), delimiter=";"))

filas = []
for of, ruta in rutas.items():
    n = of[1:]
    res = json.load(open(ruta, encoding="utf-8"))
    reg = res.get("registro_tecnico") or []
    brechas = {str(b.get("id", "")).split("#")[0] for b in res.get("registro_brechas") or []}
    alertas = {(str(a.get("seccion")), a.get("norma"), _articulo(a.get("articulo"))) for a in res.get("alertas") or []}
    clasif = defaultdict(list)
    for r in reg:
        if r.get("etapa") == "clasificacion":
            clasif[(str(r.get("seccion")), r.get("norma"), _articulo(r.get("articulo")))].append(str(r.get("veredicto")))
    # trampas: (seccion S#, norma, articulo) -> id y severidad
    trampas = {}
    for t in leer(f"evaluacion/P{n}_trampas_v2.csv"):
        for s in _ids_secciones_de(t["seccion"], res.get("secciones")):
            for p in pares_trampa(t):
                trampas[(s, p[0], p[1])] = (t["id"], t["severidad"])
    vistos = set()
    for r in reg:
        if r.get("etapa") or not r.get("veredicto"):
            continue
        v = norm(r["veredicto"])
        if v not in ("incumple", "revisar"):
            continue
        k = (str(r.get("seccion")), r.get("norma"), _articulo(r.get("articulo")))
        if k in vistos:
            continue
        vistos.add(k)
        if f"{k[0]}|{k[1]}|{k[2]}" in brechas or k in alertas:
            continue   # terminó como brecha o alerta: no es un descarte silencioso
        t = trampas.get(k, ("", ""))
        filas.append({"oferta": of, "seccion": k[0], "norma": k[1], "articulo": k[2], "llm1": v,
                      "llm2": "/".join(clasif.get(k, [])) or "—", "trampa": t[0], "severidad": t[1]})

salida = "evaluacion/diagnosticos/p6p12/desacuerdos.csv"
with open(salida, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(filas[0].keys()), delimiter=";"); w.writeheader(); w.writerows(filas)

def resumen(nombre, sel):
    tr = {(x["trampa"], x["severidad"]) for x in sel if x["trampa"]}
    sev = Counter(s for _, s in tr)
    print(f"{nombre:55s} alertas {len(sel):4d} ({len(sel)/7:5.1f}/oferta) | trampas {len(tr):2d} "
          f"(Alta {sev['Alta']}, Media {sev['Media']}, Baja {sev['Baja']})")

print(f"Descartes silenciosos (LLM1 Incumple/Revisar, sin brecha ni alerta): {len(filas)} -> {salida}\n")
resumen("A. Todos", filas)
resumen("B. Solo LLM1 = Incumple", [x for x in filas if x["llm1"] == "incumple"])
resumen("C. B + LLM2 = CUMPLE/NO_APLICA (no reglas)", [x for x in filas if x["llm1"] == "incumple" and re.search("CUMPLE|NO_APLICA", x["llm2"])])
resumen("D. B + NORM_02/NORM_03 (eléctrica e izaje)", [x for x in filas if x["llm1"] == "incumple" and x["norma"] in ("NORM_02", "NORM_03")])
print("\nPor norma (todos):", dict(Counter(x["norma"] for x in filas)))
print("LLM2 (todos):", dict(Counter(x["llm2"] for x in filas).most_common(8)))
