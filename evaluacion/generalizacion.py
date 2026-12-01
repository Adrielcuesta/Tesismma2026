# evaluacion/generalizacion.py
"""Gráfico y tabla de generalización de UNA configuración en cuatro grupos de ofertas: P1–P2 (ajuste: se ajustaron prompts, recuperación y reglas), P3–P4
(validación: se eligió la configuración y el modelo), P5 (prueba ciega, mismo generador) y P6–P12 (prueba externa, otro generador). Recall estricto y falsas alarmas sobre casos conformes con IC 95 % de Wilson, y la precisión humana si todos los extras están etiquetados (si no, n/d).

Todo sale de evaluar() (evaluar_archivo, combinar) y de tabla_comparativa.metricas sobre los JSON que ya figuran en las configs de evaluacion/ (config_*.json); no hay cifras
escritas a mano. Para cada oferta se busca la configuración en todas las configs: si dos configs la resuelven a JSON distintos, el grupo no se dibuja (no se mezclan corridas).
Un grupo tampoco se dibuja si le falta el JSON de alguna oferta o si alguna de sus corridas tiene otra firma (perfil y parámetros de recuperación, modelo, esfuerzo de razonamiento,
condición, temperatura, lineamientos) que la firma mayoritaria de la configuración.

Uso:
  python -m evaluacion.generalizacion [--configuracion "gpt-oss-120b esfuerzo bajo (elegida)"] [--salida evaluacion/resultados_p6p12]
Salidas: <salida>/grafico_g_generalizacion.png y <salida>/generalizacion.md."""
import argparse
import glob
import json
import os
import sys
from collections import Counter

from . import evaluar as E
from . import tabla_comparativa as T

CONFIGURACION = "gpt-oss-120b esfuerzo bajo (elegida)"
SALIDA = os.path.join(T.AQUI, "resultados_p6p12")
RAIZ = os.path.dirname(T.AQUI)
# (nombre corto, descripción, ofertas). La parte antes de «:» es el rótulo del eje X.
GRUPOS = [("P1–P2", "ajuste: se ajustaron prompts, recuperación y reglas", ["P1", "P2"]),
          ("P3–P4", "validación: se eligió la configuración y el modelo", ["P3", "P4"]),
          ("P5", "prueba ciega: una sola corrida, mismo generador", ["P5"]),
          ("P6–P12", "prueba externa: una sola corrida, otro generador", ["P6", "P7", "P8", "P9", "P10", "P11", "P12"])]
# grupos cuya cifra es optimista por construcción (se usaron para ajustar o para elegir): van rayados en el gráfico
GRUPOS_OPTIMISTAS = ("P1–P2", "P3–P4")
NOTA_OPTIMISTAS = "P1–P2 se usaron para ajustar y P3–P4 para elegir la configuración; sus cifras son optimistas por construcción."
OFERTAS_P1_P5 = ["P1", "P2", "P3", "P4", "P5"]
# campos de configuracion_analisis que tienen que coincidir para no mezclar configuraciones (huella_recuperacion = huella de los parámetros del perfil de recuperación)
CAMPOS_FIRMA = ("perfil_recuperacion", "huella_recuperacion", "modelo_llm_usado", "razonamiento_esfuerzo", "condicion", "thinking_verificacion", "temperature")


def configs_disponibles(carpeta: str = T.AQUI) -> list:
    """Rutas de evaluacion/config_*.json, en orden alfabético."""
    return sorted(glob.glob(os.path.join(carpeta, "config_*.json")))


def buscar_fuentes(configuracion: str, ofertas: list, configs: list) -> dict:
    """{oferta: [(config, ruta resuelta)]}: cada config que trae esa oferta para la configuración, con su ruta ya resuelta ("auto" incluido; "" si no hay JSON)."""
    fuentes = {o: [] for o in ofertas}
    for ruta_cfg in configs:
        with open(ruta_cfg, encoding="utf-8") as f:
            por_oferta = (json.load(f).get("configuraciones") or {}).get(configuracion) or {}
        for o in ofertas:
            if o in por_oferta:
                fuentes[o].append((os.path.basename(ruta_cfg), T.resolver_ruta(por_oferta[o], f"{os.path.basename(ruta_cfg)} / {configuracion} / {o}")))
    return fuentes


def configs_con_todas(configuracion: str, ofertas: list, configs: list) -> list:
    """Configs que traen todas `ofertas` para la configuración (sin resolver las rutas)."""
    salida = []
    for ruta_cfg in configs:
        with open(ruta_cfg, encoding="utf-8") as f:
            por_oferta = (json.load(f).get("configuraciones") or {}).get(configuracion) or {}
        if all(o in por_oferta for o in ofertas):
            salida.append(os.path.basename(ruta_cfg))
    return salida


def firma(resultado: dict) -> tuple:
    """Lo que tiene que coincidir entre corridas de la misma configuración: CAMPOS_FIRMA de configuracion_analisis y la huella de los lineamientos."""
    ca = resultado.get("configuracion_analisis") or {}
    return tuple((c, ca.get(c)) for c in CAMPOS_FIRMA) + (("lineamientos", (resultado.get("lineamientos") or {}).get("huella")),)


def _ruta_abs(ruta: str) -> str:
    return ruta if os.path.isabs(ruta) else os.path.join(RAIZ, ruta)


def calcular(configuracion: str = CONFIGURACION, configs: list = None, grupos: list = None) -> dict:
    """Evalúa cada grupo con evaluar() y decide cuáles se dibujan. Devuelve {"grupos": [...], "firma_referencia": ..., "configs_p1_p5": [...], "configs": [...]}.
    Cada grupo: nombre, descripcion, ofertas, fuentes {oferta: (config, ruta)}, dibujar (bool), motivos [str], fila (métricas de tabla_comparativa.metricas) y evs."""
    configs = configs_disponibles() if configs is None else configs
    grupos = GRUPOS if grupos is None else grupos
    todas = [o for _, _, ofs in grupos for o in ofs]
    fuentes = buscar_fuentes(configuracion, todas, configs)
    elegidas, motivos_oferta, datos = {}, {}, {}
    for o in todas:
        rutas = {os.path.normpath(r) for _, r in fuentes[o] if r}
        if not rutas:
            motivos_oferta[o] = f"{o}: no hay corrida de «{configuracion}» en ninguna config de evaluacion/"
        elif len(rutas) > 1:
            motivos_oferta[o] = f"{o}: las configs la resuelven a JSON distintos ({'; '.join(f'{c}: {r}' for c, r in fuentes[o])}); no se mezclan"
        elif not os.path.isfile(_ruta_abs(next(iter(rutas)))):
            motivos_oferta[o] = f"{o}: el JSON {next(iter(rutas))} no existe"
        else:
            ruta = next(iter(rutas))
            elegidas[o] = (", ".join(c for c, r in fuentes[o] if r), ruta)
            datos[o] = E._cargar(_ruta_abs(ruta))
    firmas = {o: firma(d) for o, d in datos.items()}
    referencia = Counter(firmas.values()).most_common(1)[0][0] if firmas else None
    salida = []
    for nombre, descripcion, ofertas in grupos:
        motivos = [motivos_oferta[o] for o in ofertas if o in motivos_oferta]
        for o in ofertas:
            if o in firmas and firmas[o] != referencia:
                distintos = [f"{c} = {v!r} (mayoría: {dict(referencia)[c]!r})" for c, v in firmas[o] if dict(referencia)[c] != v]
                motivos.append(f"{o}: corrida con otra configuración: {'; '.join(distintos)}")
        g = {"nombre": nombre, "descripcion": descripcion, "ofertas": ofertas, "fuentes": {o: elegidas[o] for o in ofertas if o in elegidas},
             "dibujar": not motivos, "motivos": motivos, "fila": None, "evs": []}
        if g["dibujar"]:
            for o in ofertas:
                ruta = _ruta_abs(elegidas[o][1])
                gt, esp = E.cargar_gt(o), E.cargar_espejos(o)
                if not gt:
                    raise SystemExit(f"No hay trampas de la oferta {o} en el ground truth")
                g["evs"].append(E.evaluar_archivo(ruta, o, gt, esp))      # lee <json>_extras.csv si existe
            g["fila"] = T.metricas(g["evs"])
        salida.append(g)
    return {"grupos": salida, "firma_referencia": referencia, "configs_p1_p5": configs_con_todas(configuracion, OFERTAS_P1_P5, configs),
            "configs": [os.path.basename(c) for c in configs], "configuracion": configuracion}


# --- Salidas ---

def _precision(f: dict) -> str:
    """Precisión humana con IC; n/d (con la cobertura de etiquetas) si faltan extras por etiquetar."""
    if f["precision_humana"] is None:
        return f"n/d (extras etiquetados {f['extras_etiquetados']}/{f['extras_total']})"
    return T._ic(f["precision_humana_k"], f["precision_humana_n"], f["precision_humana_ic"])


def informe_md(r: dict) -> str:
    L = [f"# Generalización: {r['configuracion']}", "",
         f"Misma configuración en los {len(r['grupos'])} grupos. Recall estricto (trampa encontrada con su frase y su artículo) y falsas alarmas sobre casos conformes, con IC 95 % de Wilson; "
         "precisión humana solo si todos los extras del grupo están etiquetados. Todo se calcula con evaluar() sobre los JSON listados abajo.", "",
         "## Resultados por grupo", "",
         "| Grupo | Ofertas | Recall estricto (IC 95 %) | Falsas alarmas sobre casos conformes (IC 95 %) | Precisión humana | Brechas / oferta |", "|---|---|---|---|---|---|"]
    for g in r["grupos"]:
        f = g["fila"]
        if f:
            L.append(f"| {g['nombre']} ({g['descripcion']}) | {'+'.join(g['ofertas'])} | {T._ic(f['encontradas'], f['trampas'], f['recall_ic'])} | "
                     f"{T._ic(f['falsas_alarmas'], f['espejos'], f['falsas_ic'])} | {_precision(f)} | {f['brechas_por_oferta']:.1f} |")
        else:
            L.append(f"| {g['nombre']} ({g['descripcion']}) | {'+'.join(g['ofertas'])} | no se dibuja | no se dibuja | n/d | n/d |")
    L += ["", "## Recall por oferta", "", "| Grupo | Oferta | Recall estricto (IC 95 %) | Falsas alarmas (IC 95 %) |", "|---|---|---|---|"]
    for g in r["grupos"]:
        for e in g["evs"]:
            L.append(f"| {g['nombre']} | {e['oferta']} | {T._ic(e['encontradas'], e['n_trampas'], E.wilson(e['encontradas'], e['n_trampas']))} | "
                     f"{T._ic(e['falsas_alarmas'], e['n_espejos'], E.wilson(e['falsas_alarmas'], e['n_espejos']))} |")
    excluidos = [g for g in r["grupos"] if not g["dibujar"]]
    if excluidos:
        L += ["", "## Grupos que no se dibujan", ""]
        L += [f"- {g['nombre']}: " + " | ".join(g["motivos"]) for g in excluidos]
    L += ["", "## Fuente de cada oferta", "",
          f"Configs revisadas: {', '.join(r['configs'])}. Config con P1–P5 para esta configuración: "
          f"{', '.join(r['configs_p1_p5']) if r['configs_p1_p5'] else 'ninguna; cada oferta se toma de la config que la trae (columna Config)'}.", "",
          "| Grupo | Oferta | Config | JSON |", "|---|---|---|---|"]
    for g in r["grupos"]:
        for o in g["ofertas"]:
            config, ruta = g["fuentes"].get(o, ("—", "sin JSON"))
            L.append(f"| {g['nombre']} | {o} | {config} | {ruta.replace(os.sep, '/')} |")
    if r["firma_referencia"]:
        L += ["", "Firma común de las corridas (configuracion_analisis del JSON): " + "; ".join(f"{c} = {v}" for c, v in r["firma_referencia"]) + ". "
              "Un grupo con alguna corrida de otra firma no se dibuja. El JSON no registra una versión del prompt; lo que sí registra es la huella de los lineamientos que "
              "recibe la clasificación (campo lineamientos), incluida en la firma."]
    L += ["", "## Notas", "",
          f"- {NOTA_OPTIMISTAS}",
          "- P5 es la prueba ciega: una sola corrida con la configuración congelada.",
          "- P6–P12 (prueba externa) vienen de otro generador de ofertas, con su propio ground truth; una sola corrida con la configuración congelada y la misma lógica de detección.",
          "- Los denominadores de las falsas alarmas difieren entre grupos (casos conformes de cada oferta); comparar los intervalos, no solo el punto.", ""]
    return "\n".join(L)


def _rotulo(descripcion: str) -> str:
    """Descripción corta del grupo para el eje X, una línea por tramo separado por coma (para que los rótulos vecinos no se pisen)."""
    return descripcion.split(":")[0].replace(", ", ",\n")


def grafico(r: dict, ruta: str):
    """Dos paneles (recall estricto y falsas alarmas sobre casos conformes), una barra por grupo con su IC 95 % de Wilson. El grupo de ajuste va rayado. Los grupos que
    no se dibujan dejan su lugar con la leyenda «no se dibuja». La precisión humana (o n/d) va en el rótulo de cada grupo. Los grupos de ajuste y validación van rayados."""
    plt = T._plt()
    grupos = r["grupos"]
    fig, ejes = plt.subplots(1, 2, figsize=(16, 7.5))
    for eje, titulo, num, den, ic in ((ejes[0], "Recall estricto", "encontradas", "trampas", "recall_ic"),
                                      (ejes[1], "Falsas alarmas sobre casos conformes", "falsas_alarmas", "espejos", "falsas_ic")):
        for i, g in enumerate(grupos):
            f = g["fila"]
            if not f:
                eje.text(i, 0.03, "no se dibuja\n(ver generalizacion.md)", ha="center", va="bottom", fontsize=11, color="#555555")
                continue
            v = f[num] / f[den]
            lo, hi = f[ic]
            ajuste = g["nombre"] in GRUPOS_OPTIMISTAS
            eje.bar(i, v, 0.55, color="white" if ajuste else T.AZUL, edgecolor=T.AZUL, hatch="//" if ajuste else None, linewidth=1.5,
                    yerr=[[v - lo], [hi - v]], ecolor="#555555", capsize=5)
            eje.text(i, hi + 0.02, f"{v:.0%}\n{f[num]}/{f[den]}", ha="center", va="bottom", fontsize=13)
        eje.set_title(titulo, loc="left")
        eje.set_xticks(range(len(grupos)), [f"{g['nombre']}\n{_rotulo(g['descripcion'])}\nPrec. humana: "
                                            f"{T._pc(g['fila']['precision_humana']) if g['fila'] else 'n/d'}" for g in grupos], fontsize=11)
        eje.set_xlim(-0.6, len(grupos) - 0.4)
        eje.set_ylim(0, 1.15)
        eje.yaxis.set_major_formatter(lambda v, _: f"{v:.0%}")
        eje.grid(axis="y", color="#e5e5e5")
        eje.set_axisbelow(True)
    fig.suptitle(r["configuracion"], x=0.01, ha="left", fontsize=16)
    fig.text(0.01, 0.005, f"Barras de error: IC 95 % de Wilson. Rayado: {NOTA_OPTIMISTAS}",
             fontsize=12, color="#555555")
    fig.tight_layout(rect=(0, 0.04, 1, 0.96))
    fig.savefig(ruta, dpi=200)
    plt.close(fig)


def generar(salida: str = SALIDA, configuracion: str = CONFIGURACION, configs: list = None) -> dict:
    os.makedirs(salida, exist_ok=True)
    r = calcular(configuracion, configs)
    for g in r["grupos"]:
        if not g["dibujar"]:
            print(f"Aviso: {g['nombre']} no se dibuja: {' | '.join(g['motivos'])}", file=sys.stderr)
    rutas = {"md": os.path.join(salida, "generalizacion.md")}
    with open(rutas["md"], "w", encoding="utf-8") as f:
        f.write(informe_md(r))
    if any(g["dibujar"] for g in r["grupos"]):
        rutas["png"] = os.path.join(salida, "grafico_g_generalizacion.png")
        grafico(r, rutas["png"])
    else:
        print("Aviso: ningún grupo tiene corridas comparables; no se genera grafico_g_generalizacion.png.", file=sys.stderr)
    return {**r, "rutas": rutas}


def main(argv=None):
    p = argparse.ArgumentParser(description="Generalización de una configuración: P1–P2 (ajuste), P3–P4 (validación), P5 (prueba ciega) y P6–P12 (prueba externa)")
    p.add_argument("--configuracion", default=CONFIGURACION, help=f"nombre de la configuración en las configs de evaluacion/ (por defecto «{CONFIGURACION}»)")
    p.add_argument("--salida", default=SALIDA, help="carpeta de salida (por defecto evaluacion/resultados_p6p12)")
    a = p.parse_args(argv)
    r = generar(a.salida, a.configuracion)
    for ruta in r["rutas"].values():
        print(f"Guardado: {ruta}")
    return r


if __name__ == "__main__":
    main()
