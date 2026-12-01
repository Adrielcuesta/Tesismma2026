import json
import os

import pytest

from evaluacion import evaluar as ev
from evaluacion import generalizacion as G
from evaluacion import tabla_comparativa as tc

GT = [
    {"id": "P9-01", "oferta": "P9", "seccion": "3", "fragmento_trampa": "la cantidad ofertada es de una unidad", "norma": "NORM_01", "articulo": "4.2",
     "articulos_equivalentes": "", "clase": "Mayor", "nivel": "Alto", "responsable": "Gerencia A"},
    {"id": "P9-02", "oferta": "P9", "seccion": "4", "fragmento_trampa": "texto que nadie cita", "norma": "NORM_04", "articulo": "3.1",
     "articulos_equivalentes": "", "clase": "Crítico", "nivel": "Medio", "responsable": "Gerencia D"},
]
ESPEJOS = [{"proyecto": "Proyecto 9", "seccion": "3", "cita_conforme": "La cantidad de apoyos cumple con dos unidades", "norma": "NORM_01", "articulo": "4.3", "espejo_de_trampa": "P9-01"}]
FIRMA = {"perfil_recuperacion": "elegido", "huella_recuperacion": "h1", "modelo_llm_usado": "m", "razonamiento_esfuerzo": "low", "condicion": "rag_verificacion",
         "thinking_verificacion": False, "temperature": 0}
GRUPOS = [("P1–P2", "ajuste: x", ["P1", "P2"]), ("P3–P5", "retenidas", ["P3", "P5"]), ("P6–P12", "externa", ["P6"])]
CONFIG = "gpt (elegida)"


def _brecha(cita, norma, articulo):
    return {"seccion": "3", "seccion_oferta": "3 Sección", "norma": norma, "articulo": articulo, "cita": cita, "clase": "Mayor", "nivel": "Alto", "responsable": "G",
            "titulo": "t", "enunciado": "e", "motivo": "m", "texto_articulo": f"Texto del {norma} {articulo}", "oraciones_texto": {"O1": cita}}


def _json(tmp_path, oferta, **firma):
    """JSON de resultados: encuentra P9-01 y no P9-02 (recall 1/2 por oferta), con la firma dada."""
    ruta = tmp_path / f"{oferta}.json"
    ruta.write_text(json.dumps({"configuracion_analisis": {**FIRMA, **firma}, "lineamientos": {"huella": "L"},
                                "registro_brechas": [_brecha("Se indica que la cantidad ofertada es de una unidad.", "NORM_01", "4.2")],
                                "riesgos": [{}], "solicitudes": [], "alertas": []}), encoding="utf-8")
    return str(ruta)


def _configs(tmp_path, por_config: dict) -> list:
    rutas = []
    for nombre, ofertas in por_config.items():
        ruta = tmp_path / f"config_{nombre}.json"
        ruta.write_text(json.dumps({"configuraciones": {CONFIG: ofertas}}), encoding="utf-8")
        rutas.append(str(ruta))
    return rutas


@pytest.fixture(autouse=True)
def _gt(monkeypatch):
    monkeypatch.setattr(G.E, "cargar_gt", lambda o: [dict(r) for r in GT])
    monkeypatch.setattr(G.E, "cargar_espejos", lambda o: [dict(r) for r in ESPEJOS])


def test_calcula_cada_grupo_con_evaluar_y_cuenta_sobre_el_total_de_trampas(tmp_path):
    configs = _configs(tmp_path, {"a": {o: _json(tmp_path, o) for o in ["P1", "P2", "P3"]}, "b": {"P5": _json(tmp_path, "P5")}, "c": {"P6": _json(tmp_path, "P6")}})
    r = G.calcular(CONFIG, configs, GRUPOS)
    assert [g["dibujar"] for g in r["grupos"]] == [True, True, True]
    f = r["grupos"][1]["fila"]
    esperado = ev.combinar([ev.evaluar_archivo(r["grupos"][1]["fuentes"][o][1], o, GT, ESPEJOS) for o in ["P3", "P5"]])
    assert (f["encontradas"], f["trampas"]) == (esperado["encontradas"], esperado["n_trampas"]) == (2, 4)
    assert r["grupos"][1]["fuentes"]["P5"][0] == "config_b.json"
    assert r["configs_p1_p5"] == []                # ninguna config trae P1–P5 juntas


def test_un_grupo_con_otra_firma_o_sin_json_no_se_dibuja_y_se_explica(tmp_path):
    configs = _configs(tmp_path, {"a": {"P1": _json(tmp_path, "P1"), "P2": _json(tmp_path, "P2"), "P3": _json(tmp_path, "P3"),
                                        "P5": _json(tmp_path, "P5", perfil_recuperacion="local")}})
    r = G.calcular(CONFIG, configs, GRUPOS)
    por_nombre = {g["nombre"]: g for g in r["grupos"]}
    assert por_nombre["P1–P2"]["dibujar"] and not por_nombre["P3–P5"]["dibujar"] and not por_nombre["P6–P12"]["dibujar"]
    assert "perfil_recuperacion" in por_nombre["P3–P5"]["motivos"][0] and por_nombre["P3–P5"]["fila"] is None
    assert "no hay corrida" in por_nombre["P6–P12"]["motivos"][0]


def test_dos_configs_con_json_distintos_para_la_misma_oferta_no_se_mezclan(tmp_path):
    otro = tmp_path / "otro"
    otro.mkdir()
    configs = _configs(tmp_path, {"a": {"P6": _json(tmp_path, "P6")}, "b": {"P6": _json(otro, "P6")}})
    r = G.calcular(CONFIG, configs, GRUPOS)
    g = r["grupos"][2]
    assert not g["dibujar"] and "JSON distintos" in g["motivos"][0]


def test_generar_escribe_md_con_conteos_y_nota_de_ajuste_y_png_sin_series_repetidas(tmp_path, monkeypatch):
    pytest.importorskip("matplotlib")
    configs = _configs(tmp_path, {"a": {o: _json(tmp_path, o) for o in ["P1", "P2", "P3", "P5", "P6"]}})
    monkeypatch.setattr(G, "GRUPOS", GRUPOS)
    plt = tc._plt()
    figuras = []
    monkeypatch.setattr(plt, "close", lambda fig=None: figuras.append(fig))
    r = G.generar(str(tmp_path / "salida"), CONFIG, configs)
    md = open(r["rutas"]["md"], encoding="utf-8").read()
    assert "| P1–P2 (ajuste: x) | P1+P2 | 2/4 (50%;" in md
    assert "P1–P2 se usaron para ajustar y P3–P4 para elegir la configuración; sus cifras son optimistas por construcción" in md
    assert "| P3–P5 | P5 | 1/2 (50%;" in md and "config_a.json" in md
    assert os.path.getsize(r["rutas"]["png"]) > 1000 and len(figuras) == 1
    for eje in figuras[0].axes:
        etiquetas = [e for e in eje.get_legend_handles_labels()[1] if not e.startswith("_")]
        assert len(etiquetas) == len(set(etiquetas))


def test_los_grupos_son_las_cuatro_etapas_de_la_evaluacion_sin_repetir_ofertas():
    assert [g[0] for g in G.GRUPOS] == ["P1–P2", "P3–P4", "P5", "P6–P12"]
    assert [g[1].split(":")[0] for g in G.GRUPOS] == ["ajuste", "validación", "prueba ciega", "prueba externa"]
    assert [o for _, _, ofertas in G.GRUPOS for o in ofertas] == [f"P{i}" for i in range(1, 13)]
    assert G.GRUPOS_OPTIMISTAS == ("P1–P2", "P3–P4") and G.CONFIGURACION == "gpt-oss-120b esfuerzo bajo (elegida)"
