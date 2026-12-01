import importlib.util
import os

import pytest

from scripts import config, rag_components, recuperar
from scripts.schemas import VerificacionArticulo

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir)


@pytest.fixture
def app_mod(tmp_path, monkeypatch):
    """app.py importado sin descargar nada: el modelo de embeddings «existe» (una carpeta temporal)."""
    monkeypatch.setattr(config, "LOCAL_EMBEDDING_MODEL_PATH", str(tmp_path))
    spec = importlib.util.spec_from_file_location("app_bajo_prueba", os.path.join(RAIZ, "app.py"))
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    modulo.app.config["TESTING"] = True
    return modulo


def test_la_configuracion_del_mvp_es_el_perfil_elegido_con_gpt_oss_y_el_local_como_opcion():
    assert config.PERFIL_APP_DEFECTO == "elegido" and config.PERFIL_ELEGIDO_CARGADO is True
    assert config.MODELO_APP_DEFECTO == "openai/gpt-oss-120b" and config.MODELOS_APP == ("openai/gpt-oss-120b", config.OLLAMA_MODEL)
    assert config.LLM_MODELS["openai/gpt-oss-120b"]["provider"] == "deepinfra" and config.LLM_MODELS["openai/gpt-oss-120b"]["api_key_env"] == "DEEPINFRA_API_KEY"
    assert "openai/gpt-oss-120b" in config.PRECIOS_NUBE and "openai/gpt-oss-120b" in config.NUBE_MODELOS_RAZONAMIENTO_FIJO     # sin precio no arranca


def test_la_interfaz_ofrece_solo_gpt_oss_primero_y_el_modelo_local(app_mod):
    html = app_mod.app.test_client().get("/").get_data(as_text=True)
    opciones = [l for l in html.splitlines() if "<option" in l]
    assert len(opciones) == 2
    assert 'value="openai/gpt-oss-120b"' in opciones[0] and f'value="{config.OLLAMA_MODEL}"' in opciones[1]      # la primera opción es la que queda seleccionada


def test_analizar_aplica_el_perfil_elegido_y_llama_a_run_analysis_con_el_modelo_elegido(app_mod, monkeypatch):
    aplicados, llamadas = [], []
    monkeypatch.setattr(app_mod.recuperar, "aplicar_perfil", lambda nombre: aplicados.append(nombre) or {})
    monkeypatch.setattr(app_mod, "run_analysis", lambda **kw: llamadas.append(kw) or "README.md")
    r = app_mod.app.test_client().post("/analyze", data={"llm_model": config.MODELO_APP_DEFECTO, "use_default_kb": "yes", "use_existing_project_file": "yes"})
    assert r.status_code == 200
    assert aplicados == ["elegido"]
    assert llamadas == [{"selected_llm_model_id": "openai/gpt-oss-120b", "directorio_kb": None, "directorio_proyecto": None}]
    r.close()
    llamadas.clear(); aplicados.clear()
    app_mod.app.test_client().post("/analyze", data={"llm_model": config.OLLAMA_MODEL, "use_default_kb": "yes", "use_existing_project_file": "yes"}).close()
    assert aplicados == ["elegido"] and llamadas[0]["selected_llm_model_id"] == config.OLLAMA_MODEL           # el local usa el mismo perfil


def test_aplicar_el_perfil_elegido_deja_la_recuperacion_medida():
    previo = {k: getattr(config, k) for k in config.PERFILES_RECUPERACION["elegido"]}
    try:
        recuperar.aplicar_perfil("elegido")
        assert (config.K_SUBSECCION, config.TOP_DENSA_SUBSECCION, config.TOP_N_SUBSECCION, config.VERIFICAR_TOPE) == (10, 10, 0, 39)
        assert (config.ORACIONES_N, config.ORACIONES_CUPO, config.EMBEDDING_BACKEND) == (2, 15, "bge-m3")
    finally:
        for k, v in previo.items():
            setattr(config, k, v)


def test_get_llm_instance_deepinfra_arma_el_cliente_de_nube_con_json_schema_estricto(monkeypatch):
    monkeypatch.setenv("DEEPINFRA_API_KEY", "clave-de-prueba")
    runnable = rag_components.get_llm_instance("openai/gpt-oss-120b", formato=VerificacionArticulo.model_json_schema(), num_predict=1024)
    assert hasattr(runnable, "invoke")
    llm = rag_components.get_llm_openai_compatible("deepinfra", "openai/gpt-oss-120b", esquema=VerificacionArticulo.model_json_schema())
    rf = llm.model_kwargs["response_format"]
    assert rf["type"] == "json_schema" and rf["json_schema"]["strict"] is True and rf["json_schema"]["name"] == "VerificacionArticulo"
    # el comentario general es texto libre: sin response_format
    assert "response_format" not in rag_components.get_llm_openai_compatible("deepinfra", "openai/gpt-oss-120b", texto=True).model_kwargs
    # con una clase pydantic sigue igual que antes
    assert rag_components.get_llm_openai_compatible("deepinfra", "openai/gpt-oss-120b", esquema=VerificacionArticulo).model_kwargs["response_format"]["json_schema"]["name"] == "VerificacionArticulo"


FIXTURE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "resultado_ejemplo.json")


@pytest.fixture
def resultados(tmp_path, monkeypatch):
    """datos/Resultados temporal con el JSON de ejemplo en P10 (perfil elegido) y otro en P2."""
    import shutil
    base = tmp_path / "Resultados"
    for carpeta, nombre in (("P10_oferta_X", "analisis_riesgos_P10_oferta_X_20261124_000000_deepinfra-gpt-oss-120b-elegido.json"),
                            ("P10_oferta_X", "analisis_riesgos_P10_oferta_X_20261124_000001.json"),
                            ("P2_oferta_Y", "analisis_riesgos_P2_oferta_Y_20261114_000000.json")):
        (base / carpeta).mkdir(parents=True, exist_ok=True)
        shutil.copy(FIXTURE, base / carpeta / nombre)
    (base / "P2_oferta_Y" / "recuperacion_elegido_P2.json").write_text("{}", encoding="utf-8")       # no es un análisis: no se lista
    monkeypatch.setattr(config, "DIRECTORIO_RESULTADOS_BASE", str(base))
    return base


def test_demo_lista_los_json_por_oferta_con_el_perfil_elegido_primero(app_mod, resultados):
    jsons = app_mod.jsons_guardados()
    assert [j.split("/")[0] for j in jsons] == ["P2_oferta_Y", "P10_oferta_X", "P10_oferta_X"]          # P2 antes que P10 (orden numérico)
    assert jsons[1].endswith("-elegido.json") and not any("recuperacion_" in j for j in jsons)


def test_demo_no_sale_de_la_carpeta_de_resultados(app_mod, resultados):
    assert app_mod.ruta_json_demo("../../README.md") is None and app_mod.ruta_json_demo("") is None
    assert app_mod.ruta_json_demo("P2_oferta_Y/no_existe.json") is None
    assert app_mod.app.test_client().get("/demo?json=../../app.py").status_code == 404


def test_riesgos_priorizados_ordena_por_nivel_y_clase_y_trae_cita_articulo_y_solicitud(app_mod):
    import json
    datos = json.load(open(FIXTURE, encoding="utf-8"))
    filas = app_mod.riesgos_priorizados(datos)
    assert len(filas) == len(datos["riesgos"])
    niveles = [f["nivel"] for f in filas]
    assert niveles == sorted(niveles, key=["Alto", "Medio", "Bajo"].index)
    r1 = next(f for f in filas if f["id"] == "R1")
    assert r1["articulos"] == "NORM_03 Art. 2.1; NORM_03 Art. 2.4" and "plan de izaje" in r1["cita"] and "plan de izaje aprobado" in r1["solicitud"]
    assert r1["clase"] == "Crítico" and r1["responsable"] and r1["plazo"]


def test_demo_muestra_la_lista_y_el_dashboard_sin_llamar_a_ningun_modelo(app_mod, resultados, monkeypatch):
    monkeypatch.setattr(app_mod, "MODO_DEMO", True)
    monkeypatch.setattr(app_mod, "run_analysis", lambda **kw: pytest.fail("el modo demo no debe analizar"))
    cliente = app_mod.app.test_client()
    assert cliente.get("/").status_code == 302                                   # en modo demo, la portada lleva a /demo
    rel = app_mod.jsons_guardados()[1]
    html = cliente.get(f"/demo?json={rel}").get_data(as_text=True)
    assert "Riesgos priorizados" in html and "NORM_03 Art. 2.1" in html and "Izaje crítico sin plan aprobado" in html
    r = cliente.get(f"/demo/dashboard?json={rel}")
    assert r.status_code == 200 and "Resumen ejecutivo" in r.get_data(as_text=True)
    r.close()
    r = cliente.post("/analyze", data={"llm_model": config.MODELO_APP_DEFECTO, "use_default_kb": "yes", "use_existing_project_file": "yes"})
    assert r.status_code == 302 and r.headers["Location"].endswith("/demo")


def test_get_llm_instance_deepinfra_sin_clave_falla_con_un_mensaje_claro(monkeypatch):
    monkeypatch.delenv("DEEPINFRA_API_KEY", raising=False)
    with pytest.raises(ValueError, match="DEEPINFRA|Clave API"):
        rag_components.get_llm_instance("openai/gpt-oss-120b", formato={"title": "X"})


def test_demo_pone_primero_la_corrida_del_modelo_del_mvp_aunque_otra_sea_mas_reciente(app_mod, resultados):
    import time
    otra = resultados / "P10_oferta_X" / "analisis_riesgos_P10_oferta_X_20261124_000002_local-qwen3-8b-elegido.json"
    otra.write_text("{}", encoding="utf-8")
    futuro = time.time() + 3600
    os.utime(otra, (futuro, futuro))                                                     # la más reciente, pero no es la del modelo del MVP
    p10 = [j for j in app_mod.jsons_guardados() if j.startswith("P10")]
    assert p10[0].endswith("deepinfra-gpt-oss-120b-elegido.json") and p10[1].endswith("local-qwen3-8b-elegido.json")
