# Detalle trampa por trampa de P6-P12 (solo lectura: no escribe nada en evaluacion/ salvo el CSV de salida en diagnosticos/p6p12)
import csv, json, os, sys
sys.path.insert(0, os.getcwd())
from evaluacion.evaluar import evaluar

CFG = json.load(open("evaluacion/config_p6p12.json", encoding="utf-8"))
rutas = list(CFG["configuraciones"].values())[0]

def leer(r):
    with open(r, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))

filas, total = [], 0
for of, ruta in rutas.items():
    n = of[1:]
    gt = []
    for t in leer(f"evaluacion/P{n}_trampas_v2.csv"):
        gt.append({**t, "articulos_equivalentes": t.get("articulos_equivalentes", "")})
    espejos = [{"seccion": c["seccion"], "cita_conforme": c["frase"], "norma": c["norma"], "articulo": c["articulo"], "proyecto": f"Proyecto {n}"}
               for c in leer(f"evaluacion/P{n}_conformes_v2.csv")]
    res = json.load(open(ruta, encoding="utf-8"))
    out = evaluar(res, gt, espejos, oferta=of)
    sev = {t["id"]: t["severidad"] for t in gt}
    sec = {t["id"]: t["seccion"] for t in gt}
    for t in out["trampas"]:
        total += t["estado"] == "encontrada"
        filas.append({"oferta": of, "id": t["id"], "severidad": sev.get(t["id"], ""), "seccion": sec.get(t["id"], ""),
                      "articulo_gt": f'{t["norma"]} {t["articulo"]}', "estado": t["estado"], "articulo_citado": t["articulo_citado"],
                      "perdida": t["perdida"], "verificacion": t["veredicto_verificacion"], "clasificacion": t["veredicto_clasificacion"],
                      "como_alerta": t["como_alerta"], "por_frase": t["por_frase"]})

os.makedirs("evaluacion/diagnosticos/p6p12", exist_ok=True)
salida = "evaluacion/diagnosticos/p6p12/detalle_trampas.csv"
with open(salida, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(filas[0].keys()), delimiter=";")
    w.writeheader(); w.writerows(filas)
print(f"Trampas: {len(filas)} | encontradas: {total} (la tabla oficial dice 55) | guardado en {salida}")
from collections import Counter
print(Counter(f["estado"] for f in filas)); print(Counter(f["perdida"] for f in filas))
