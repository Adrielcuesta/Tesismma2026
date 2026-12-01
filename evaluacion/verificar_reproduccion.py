# evaluacion/verificar_reproduccion.py
"""Verifica que las cifras de la tesis se reproducen con el código y los JSON de esta rama.

Para cada config de evaluacion/ regenera la tabla con tabla_comparativa.generar (sin gráficos, en una carpeta temporal) y la compara con la tabla guardada en el
histórico (git show <tag>:<ruta>; por defecto el tag v1-historico-completo). Las métricas clave (recall, Recall@artículo, falsas alarmas, brechas, precisión humana,
extras etiquetados, kappa de clase y críticos) tienen que dar exactamente igual; el resto de las columnas comunes se informa aparte. P5 no tiene tabla_comparativa
en el histórico: se compara trampa por trampa (estado y dónde se pierde) contra el CSV que escribió evaluar.py para ese JSON.

No llama a ningún modelo ni a ninguna API: solo lee los JSON con evaluar().

Uso:
  python -m evaluacion.verificar_reproduccion [--tag v1-historico-completo] [--informe docs/VERIFICACION.md]
Sale con código 1 si alguna métrica clave difiere o falta una fila."""
import argparse
import csv
import io
import os
import subprocess
import sys
import tempfile
from contextlib import redirect_stderr

from . import tabla_comparativa as T

RAIZ = os.path.dirname(T.AQUI)
TAG = "v1-historico-completo"
# (config, tabla histórica a comparar, descripción)
TABLAS = [("evaluacion/config_final.json", "evaluacion/resultados_finales/tabla_comparativa.csv", "v1: P1–P4, cuatro configuraciones (ajuste y validación)"),
          ("evaluacion/config_reeval.json", "evaluacion/resultados_reeval/tabla_comparativa.csv", "Reevaluación con la recuperación elegida: P1–P4 (ajuste y validación)"),
          ("evaluacion/config_p6p12.json", "evaluacion/resultados_p6p12/tabla_comparativa.csv", "Prueba externa P6–P12")]
# P5: el CSV por trampa que escribió evaluar.py en el histórico para el JSON oficial
P5 = ("evaluacion/config_p5.json", "datos/Resultados/P5_oferta_CMP5000/evaluacion_P5_20261116_000148.csv", "Prueba ciega P5")
# Diferencias conocidas y aceptadas por el autor, por config: cada una es una causa con las celdas exactas (configuración, conjunto, columna) -> (histórico, ahora).
# Solo se aceptan esos valores exactos: cualquier otra diferencia, o la misma celda con otro valor, sigue dando DIFIERE.
ACEPTADAS = {"evaluacion/config_final.json": [{
    "causa": ("Corrección de la normalización del evaluador (commit 8c7c095, 14-11-2026): `evaluar.norm` trata «|» (celdas de tabla) como espacio. La tabla de v1 "
              "del histórico se guardó antes de ese cambio; con la normalización actual se reconoce un caso conforme más de P1 marcado como brecha por "
              "«qwen3:8b local» (P1: 5 → 6 falsas alarmas; P1–P2: 12 → 13; P1–P4: 32 → 33; cambian también sus IC). Es el mismo JSON: la tabla de la "
              "reevaluación, guardada después de ese cambio, ya traía 13 y 33. No es efecto de la limpieza del repositorio. Aceptada por el autor el "
              "01-12-2026: vale 13, y `evaluacion/resultados_finales/` se regeneró con el código actual."),
    "celdas": {("qwen3:8b local", "P1–P2 desarrollo", "falsas_alarmas"): ("12", "13"),
               ("qwen3:8b local", "P1–P4 total", "falsas_alarmas"): ("32", "33")}}]}
CLAVES = ["encontradas", "trampas", "recall", "recall_articulo", "falsas_alarmas", "espejos", "brechas_total", "brechas_por_oferta", "precision_humana",
          "precision_humana_k", "extras_etiquetados", "extras_total", "kappa_clase", "criticos_n", "criticos_encontrados"]


def git_show(tag: str, ruta: str):
    """Contenido de <tag>:<ruta> (texto) o None si no está."""
    r = subprocess.run(["git", "show", f"{tag}:{ruta}"], cwd=RAIZ, capture_output=True)
    return r.stdout.decode("utf-8-sig") if r.returncode == 0 else None


def leer_csv(texto: str) -> list:
    return list(csv.DictReader(io.StringIO(texto.lstrip("﻿")), delimiter=";"))


def _igual(a: str, b: str) -> bool:
    """Mismo valor: igual como texto o, si los dos son números, igual hasta 1e-9 (la tabla guarda floats con repr)."""
    if (a or "") == (b or ""):
        return True
    try:
        return abs(float(a) - float(b)) < 1e-9
    except (TypeError, ValueError):
        return False


def separar_aceptadas(r: dict, aceptadas: list) -> dict:
    """Pasa de difs_clave a difs_explicadas las diferencias que coinciden exactamente (celda y valores) con una causa aceptada.
    causas_explicadas: las causas con al menos una celda encontrada."""
    explicadas, restantes, causas = [], [], []
    for d in r["difs_clave"]:
        k, c, h, n = d
        i = next((i for i, a in enumerate(aceptadas) if a["celdas"].get((k[0], k[1], c)) == (h, n)), None)
        if i is None:
            restantes.append(d)
        else:
            explicadas.append(d)
            if aceptadas[i]["causa"] not in causas:
                causas.append(aceptadas[i]["causa"])
    return {**r, "difs_clave": restantes, "difs_explicadas": explicadas, "causas_explicadas": causas}


def comparar_tablas(nuevas: list, historicas: list, aceptadas: list = ()) -> dict:
    """Compara fila por fila (clave: configuración y conjunto). Devuelve filas comparadas, diferencias en CLAVES, diferencias en otras columnas comunes,
    filas que faltan en la nueva y filas nuevas que no estaban en la histórica. Las diferencias en CLAVES que figuran en `aceptadas` van a difs_explicadas."""
    clave = lambda f: (f["configuracion"], f["conjunto"])
    hist, nue = {clave(f): f for f in historicas}, {clave(f): f for f in nuevas}
    comunes = [c for c in historicas[0] if nuevas and c in nuevas[0]] if historicas else []
    salida = {"filas": [], "difs_clave": [], "difs_otras": [], "faltan": sorted(set(hist) - set(nue)), "sobran": sorted(set(nue) - set(hist)),
              "columnas_nuevas": [c for c in (nuevas[0] if nuevas else {}) if historicas and c not in historicas[0]]}
    for k in [k for k in hist if k in nue]:
        h, n = hist[k], nue[k]
        salida["filas"].append((k, n))
        for c in comunes:
            if c in ("configuracion", "conjunto"):
                continue
            if not _igual(h[c], n[c]):
                (salida["difs_clave"] if c in CLAVES else salida["difs_otras"]).append((k, c, h[c], n[c]))
    return separar_aceptadas(salida, list(aceptadas))


def regenerar(config: str, carpeta: str) -> list:
    """Filas de la tabla regenerada (lista de dict del CSV) en `carpeta`; los avisos de tabla_comparativa no se imprimen."""
    cfg = T.cargar_config(os.path.join(RAIZ, config))
    actual = os.getcwd()
    os.chdir(RAIZ)          # las rutas de las configs son relativas a la raíz del repo
    try:
        with redirect_stderr(io.StringIO()):
            T.generar(cfg, carpeta, graficos=False)
    finally:
        os.chdir(actual)
    with open(os.path.join(carpeta, "tabla_comparativa.csv"), encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))


def comparar_p5(carpeta: str, tag: str) -> dict:
    """P5: estado y pérdida de cada trampa en detalle_trampas.csv (regenerado) contra el CSV de evaluar.py del histórico."""
    filas = regenerar(P5[0], carpeta)
    texto = git_show(tag, P5[1])
    with open(os.path.join(carpeta, "detalle_trampas.csv"), encoding="utf-8-sig") as f:
        nuevas = {r["id"]: r for r in csv.DictReader(f, delimiter=";")}
    if texto is None:
        return {"filas": filas, "historico": None, "difs": [], "n": 0}
    hist = {r["trampa"]: r for r in leer_csv(texto)}
    difs = [(i, c, h, n) for i in sorted(set(hist) | set(nuevas))
            for c, h, n in (("estado", hist.get(i, {}).get("encontrada"), nuevas.get(i, {}).get("estado")),
                            ("perdida", hist.get(i, {}).get("perdida"), nuevas.get(i, {}).get("perdida"))) if h != n]
    return {"filas": filas, "historico": hist, "difs": difs, "n": len(hist)}


def _fmt(f: dict) -> str:
    """Resumen de una fila: recall, falsas alarmas, brechas, precisión humana, kappa y críticos."""
    prec = f"{f['precision_humana_k']}/{f['brechas_total']}" if f.get("precision_humana") else f"n/d ({f.get('extras_etiquetados')}/{f.get('extras_total')} extras etiquetados)"
    kappa = f"{float(f['kappa_clase']):.2f}" if f.get("kappa_clase") else "n/d"
    crit = f"{f['criticos_encontrados']}/{f['criticos_n']}" if f.get("criticos_n") not in (None, "", "0") else "n/d"
    return f"{f['encontradas']}/{f['trampas']} | {f['falsas_alarmas']}/{f['espejos']} | {f['brechas_total']} | {prec} | {kappa} | {crit}"


def informe(resultados: list, p5: dict, tag: str) -> str:
    L = ["# Verificación de la reproducción de las cifras", "",
         f"Generado por `python -m evaluacion.verificar_reproduccion` (sin modelos ni API). Cada tabla se regenera con `evaluacion.tabla_comparativa` a partir de los JSON "
         f"de `datos/Resultados/` de esta rama y se compara con la tabla guardada en el histórico (`git show {tag}:<ruta>`).", "",
         "Métricas clave que tienen que coincidir exactamente: " + ", ".join(f"`{c}`" for c in CLAVES) + ".", ""]
    ok = True
    for config, historica, desc, r in resultados:
        L += [f"## {desc}", "", f"- Config: `{config}`", f"- Tabla histórica: `{historica}`"]
        if r is None:
            L += ["- **No se encontró la tabla histórica** (¿falta el tag? `git fetch --tags`).", ""]
            ok = False
            continue
        igual = not (r["difs_clave"] or r["faltan"])
        ok &= igual
        n_causas = len(r["causas_explicadas"])
        estado = ("IGUAL" + (f", con {n_causas} diferencia{'s' if n_causas > 1 else ''} explicada{'s' if n_causas > 1 else ''}" if n_causas else "")) if igual else "DIFIERE"
        L += [f"- Resultado: **{estado}** ({len(r['filas'])} filas comparadas; diferencias en métricas clave sin explicar: {len(r['difs_clave'])}; "
              f"celdas con diferencia explicada: {len(r['difs_explicadas'])}; filas que faltan: {len(r['faltan'])})", "",
              "| Configuración | Conjunto | Recall estricto | Falsas alarmas | Brechas | Precisión humana | Kappa | Críticos |", "|---|---|---|---|---|---|---|---|"]
        L += [f"| {k[0]} | {k[1]} | {_fmt(f)} |" for k, f in r["filas"]]
        L.append("")
        for k, c, h, n in r["difs_clave"]:
            L.append(f"- DIFERENCIA en {k[0]} / {k[1]}, `{c}`: histórico {h!r}, ahora {n!r}")
        for k in r["faltan"]:
            L.append(f"- FALTA la fila {k[0]} / {k[1]}")
        if r["sobran"]:
            L.append("- Filas nuevas (no estaban en la tabla histórica): " + "; ".join(f"{a} / {b}" for a, b in r["sobran"]))
        for k, c, h, n in r["difs_explicadas"]:
            L.append(f"- Diferencia explicada en {k[0]} / {k[1]}, `{c}`: histórico {h!r}, ahora {n!r}")
        for causa in r["causas_explicadas"]:
            L.append(f"- Causa conocida y aceptada: {causa}")
        if r["difs_otras"]:
            L.append(f"- Otras columnas con diferencias (no son métricas clave): {', '.join(sorted({c for _, c, _, _ in r['difs_otras']}))}")
        if r["columnas_nuevas"]:
            L.append(f"- Columnas que la tabla histórica no tenía: {', '.join(r['columnas_nuevas'])}")
        L.append("")
    L += [f"## {P5[2]}", "", f"- Config: `{P5[0]}`", f"- Referencia histórica: `{P5[1]}` (CSV por trampa de `evaluar.py`; en el histórico no hay `tabla_comparativa.csv` de P5)"]
    if p5["historico"] is None:
        L += ["- **No se encontró la referencia histórica.**", ""]
        ok = False
    else:
        ok &= not p5["difs"]
        L += [f"- Resultado: **{'IGUAL' if not p5['difs'] else 'DIFIERE'}** ({p5['n']} trampas; diferencias de estado o pérdida: {len(p5['difs'])})", "",
              "| Configuración | Conjunto | Recall estricto | Falsas alarmas | Brechas | Precisión humana | Kappa | Críticos |", "|---|---|---|---|---|---|---|---|"]
        L += [f"| {f['configuracion']} | {f['conjunto']} | {_fmt(f)} |" for f in p5["filas"]]
        L += [""] + [f"- DIFERENCIA en {i}, `{c}`: histórico {h!r}, ahora {n!r}" for i, c, h, n in p5["difs"]] + [""]
    n_expl = sum(len(r["causas_explicadas"]) for *_, r in resultados if r is not None)
    conclusion = ("Todas las métricas clave coinciden con el histórico"
                  + (f", salvo {n_expl} diferencia{'s' if n_expl > 1 else ''} explicada{'s' if n_expl > 1 else ''} y aceptada{'s' if n_expl > 1 else ''} por el autor (ver arriba)." if n_expl else "."))
    L += ["## Conclusión", "", conclusion if ok else "**Hay diferencias sin explicar: ver arriba.**", ""]
    return "\n".join(L), ok


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Regenera las tablas de evaluacion/ y las compara con las del histórico")
    p.add_argument("--tag", default=TAG, help=f"tag o rama del histórico (por defecto {TAG})")
    p.add_argument("--informe", default=os.path.join(RAIZ, "docs", "VERIFICACION.md"), help="markdown de salida (por defecto docs/VERIFICACION.md)")
    a = p.parse_args(argv)
    resultados = []
    with tempfile.TemporaryDirectory() as tmp:
        for i, (config, historica, desc) in enumerate(TABLAS):
            texto = git_show(a.tag, historica)
            nuevas = regenerar(config, os.path.join(tmp, str(i)))
            resultados.append((config, historica, desc, comparar_tablas(nuevas, leer_csv(texto), ACEPTADAS.get(config, ())) if texto is not None else None))
        p5 = comparar_p5(os.path.join(tmp, "p5"), a.tag)
    md, ok = informe(resultados, p5, a.tag)
    with open(a.informe, "w", encoding="utf-8") as f:
        f.write(md)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")   # en una consola cp1252 redirigida, «→» no se puede escribir: no debe cambiar el código de salida
    print(md)
    print(f"Informe: {a.informe}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
