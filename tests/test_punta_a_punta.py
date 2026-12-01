"""Prueba de punta a punta del pipeline v1-congelada, sin modelos: ingesta -> índice -> recuperación (perfil elegido) -> verificación (LLM 1) ->
clasificación (LLM 2) -> motor de reglas -> informe (JSON y dashboard).

- test_punta_a_punta_sin_modelos: corre siempre. La oferta y la norma salen de tests/fixtures/punta_a_punta/*.txt y se escriben como .docx (la ingesta real
  lee el .docx). El índice ChromaDB es real, en una carpeta temporal, con embeddings deterministas de prueba en lugar de BGE-M3 y un reranker falso en lugar
  de bge-reranker-v2-m3; el resto de la recuperación es el código del pipeline con el perfil «elegido». Los dos LLM devuelven respuestas fijas. El motor de
  reglas usa tests/fixtures/criterios_empresa.json.
- test_punta_a_punta_con_indice_real: solo con TESIS_PUNTA_A_PUNTA_REAL=1 y con el modelo BGE-M3 en modelos_locales/, el reranker en la caché de Hugging Face
  y el índice de la KB ya construido (python -m scripts.vector_db_manager --indexar). Recupera contra la KB real; los LLM siguen simulados.
  PowerShell:  $env:TESIS_PUNTA_A_PUNTA_REAL = "1"; venv\\Scripts\\python.exe -m pytest tests/test_punta_a_punta.py -v
"""
import glob
import hashlib
import json
import math
import os
from types import SimpleNamespace

import pytest
from langchain_community.cross_encoders import BaseCrossEncoder
from langchain_core.embeddings import Embeddings

from scripts import comentario, config, costo, lineamientos, main, rag_components, recuperar, vector_db_manager
from scripts.schemas import RiskReport

FIXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")
with open(os.path.join(FIXTURES, "criterios_empresa.json"), encoding="utf-8") as f:
    CRITERIOS = json.load(f)
LIN = {"criterios": CRITERIOS, "texto_para_el_modelo": "<criterios de prueba>", "huella": "c" * 64, "documentos": []}
CLAVES_INFORME = ("configuracion_analisis", "secciones", "registro_brechas", "riesgos", "solicitudes", "alertas", "resumen_ejecutivo", "registro_tecnico")


# --- Fixtures de texto -> .docx (la ingesta real del pipeline) ---

def _docx(origen: str, destino: str) -> str:
    """Escribe `destino` (.docx) con un párrafo por línea del fixture de texto `origen`."""
    from docx import Document as DocxDocument
    doc = DocxDocument()
    with open(os.path.join(FIXTURES, "punta_a_punta", origen), encoding="utf-8") as f:
        for linea in f.read().splitlines():
            if linea.strip():
                doc.add_paragraph(linea.strip())
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    doc.save(destino)
    return destino


class EmbeddingsDePrueba(Embeddings):
    """Bolsa de palabras con hashing (256 dimensiones, normalizada): determinista y sin modelo. Textos con palabras en común quedan cerca."""
    model_name = "embeddings-de-prueba"

    def _vector(self, texto: str) -> list:
        v = [0.0] * 256
        for token in rag_components.tokenizar(texto):
            v[int(hashlib.md5(token.encode("utf-8")).hexdigest(), 16) % 256] += 1.0
        n = math.sqrt(sum(x * x for x in v)) or 1.0
        return [x / n for x in v]

    def embed_documents(self, textos):
        return [self._vector(t) for t in textos]

    def embed_query(self, texto):
        return self._vector(texto)


class RerankerDePrueba(BaseCrossEncoder):
    """Cross-encoder falso: puntaje = proporción de palabras de la consulta que aparecen en el fragmento (entre 0 y 1)."""
    def score(self, pares):
        salida = []
        for consulta, texto in pares:
            q, t = set(rag_components.tokenizar(consulta)), set(rag_components.tokenizar(texto))
            salida.append(len(q & t) / (len(q) or 1))
        return salida


# --- LLM simulados ---

def _msg(**campos):
    return SimpleNamespace(content=json.dumps(campos), response_metadata={})


def _verificacion(entrada: dict):
    """LLM 1: Incumple solo para el par (sección de los apoyos, Art. 1.1 de apoyos de izaje); el resto Cumple o No aplica."""
    articulo, seccion = entrada["articulo"], entrada["seccion_numerada"]
    if "APOYOS DE IZAJE" in articulo and "1 unidad de apoyo" in seccion:
        cita = next(linea[1:].split("]")[0] for linea in seccion.splitlines() if "1 unidad de apoyo" in linea)      # «[O3] La oferta incluye…» -> O3
        return _msg(oraciones=[cita], dato_oferta="1 unidad de apoyo de izaje por vehículo", requisitos=["mínimo de 2 unidades de apoyo de izaje"],
                    valor_oferta=1, valor_norma=2, operador=">=", unidad="unidades", explicacion="la oferta tiene menos apoyos que el mínimo", veredicto="Incumple")
    palabras = set(rag_components.tokenizar(articulo)) & set(rag_components.tokenizar(seccion))
    return _msg(oraciones=["O1"], explicacion="sin contradicción", veredicto="Cumple" if len(palabras) > 6 else "No aplica")


DESVIO = _msg(motivo="la oferta prevé menos apoyos que el mínimo", veredicto="DESVIO", objeto_requisito="CUANTITATIVO_TECNICO", valor_ofertado="1",
              valor_exigido="2", unidad="unidades", tipo_limite="CANTIDAD", dimension_impacto="Integridad", impacto=4, titulo="Apoyos de izaje insuficientes",
              enunciado="La oferta prevé 1 apoyo de izaje por vehículo y la norma exige al menos 2.", accion="Pedir que se completen los apoyos",
              solicitud_oferente="Indicar cómo se cumplirá el mínimo de 2 apoyos de izaje por vehículo.")


class Cadena:
    def __init__(self, responder):
        self.responder, self.entradas = responder, []

    def invoke(self, entrada):
        self.entradas.append(entrada)
        return self.responder(entrada)


@pytest.fixture
def llm_simulado(monkeypatch):
    cadenas = {"verificacion": Cadena(_verificacion), "clasificacion": Cadena(lambda e: DESVIO)}
    monkeypatch.setattr(rag_components, "get_llm_instance", lambda *a, **kw: SimpleNamespace(invoke=lambda e: _msg(veredicto="No aplica")))
    monkeypatch.setattr(rag_components, "crear_cadena_verificacion", lambda llm: cadenas["verificacion"])
    monkeypatch.setattr(rag_components, "crear_cadena_clasificacion", lambda llm: cadenas["clasificacion"])
    monkeypatch.setattr(rag_components, "crear_cadena_comentario", lambda llm: (_ for _ in ()).throw(RuntimeError("sin modelo")))   # usa la plantilla
    monkeypatch.setattr(lineamientos, "cargar_lineamientos", lambda carpeta: LIN)
    monkeypatch.setattr(costo, "detectar_hardware", lambda: {"gpu": None, "vram": None})
    return cadenas


@pytest.fixture
def perfil_elegido(monkeypatch):
    """Aplica el perfil «elegido» (el de producción) y lo deshace al terminar el test."""
    for clave in config.PERFILES_RECUPERACION["elegido"]:
        monkeypatch.setattr(config, clave, getattr(config, clave))
    return recuperar.aplicar_perfil("elegido")


def _correr(tmp_path, monkeypatch, directorio_kb):
    monkeypatch.setattr(config, "DIRECTORIO_RESULTADOS_BASE", str(tmp_path / "Resultados"))
    proyecto = _docx("oferta_prueba.txt", str(tmp_path / "proyecto" / "P0_oferta_prueba.docx"))
    main.run_analysis("modelo-simulado", directorio_kb=directorio_kb, directorio_proyecto=os.path.dirname(proyecto))
    [ruta] = [r for r in glob.glob(str(tmp_path / "Resultados" / "**" / "analisis_riesgos_*.json"), recursive=True) if not r.endswith("_parcial.json")]
    with open(ruta, encoding="utf-8") as f:
        return ruta, json.load(f)


def _validar_esquema(datos: dict):
    assert all(k in datos for k in CLAVES_INFORME), [k for k in CLAVES_INFORME if k not in datos]
    RiskReport.model_validate({k: v for k, v in datos.items() if k in RiskReport.model_fields})
    assert datos["configuracion_analisis"]["modo_generacion"] == "verificacion" and datos["configuracion_analisis"]["condicion"] == "rag_seccion"


def test_punta_a_punta_sin_modelos(tmp_path, monkeypatch, llm_simulado, perfil_elegido):
    kb = tmp_path / "Normativa"
    _docx("NORM_01_prueba.txt", str(kb / "NORM_01_prueba.docx"))
    indice = tmp_path / "chroma"
    monkeypatch.setattr(config, "rutas_indice", lambda backend=None: {"path": str(indice), "collection": "kb_prueba", "manifest": str(tmp_path / "manifest.json")})
    monkeypatch.setattr(vector_db_manager, "get_embedding_function", lambda nombre: EmbeddingsDePrueba())
    monkeypatch.setattr(rag_components, "_get_reranker_model", lambda nombre: RerankerDePrueba())

    ruta, datos = _correr(tmp_path, monkeypatch, str(kb))

    # ingesta: tres secciones con sus títulos; índice: un fragmento por artículo (más el preámbulo, que no se verifica)
    assert [s["titulos"] for s in datos["secciones"]] == [["1. Equipamiento", "1.1 Apoyos de izaje"], ["2. Documentación", "2.1 Informes de ensayo"],
                                                          ["3. Plazos", "3.1 Plazo de entrega"]]
    assert os.path.isfile(indice / "chroma.sqlite3")
    # recuperación: el perfil elegido (K=10, sin tope efectivo) trae los cuatro artículos a cada sección y ningún preámbulo
    for s in datos["secciones"]:
        assert sorted(f["articulo"] for f in s["fragmentos"]) == ["1.1", "1.2", "1.3", "2.1"]
    assert datos["configuracion_analisis"]["k_subseccion"] == 10 and datos["configuracion_analisis"]["tope_fragmentos_por_seccion"] == 39
    # verificación: una llamada por par (3 secciones x 4 artículos) y una clasificación por cada Incumple
    assert len(llm_simulado["verificacion"].entradas) == 12 and len(llm_simulado["clasificacion"].entradas) == 1
    _validar_esquema(datos)
    # la brecha conocida termina como riesgo, con lo que calcula el motor de reglas (no el LLM)
    [brecha] = datos["registro_brechas"]
    assert (brecha["seccion"], brecha["norma"], brecha["articulo"]) == ("S1", "NORM_01", "1.1") and "1 unidad de apoyo" in brecha["cita"]
    [riesgo] = datos["riesgos"]
    assert riesgo["clase"] == brecha["clase"] == "Mayor"
    assert riesgo["nivel"] == brecha["nivel"] == "Alto"
    assert riesgo["responsable"] == brecha["responsable"] == "Gerencia de Infraestructura y Vías"
    assert [(c["norma"], c["articulo"]) for c in riesgo["citas"]] == [("NORM_01", "1.1")]
    assert datos["solicitudes"] and datos["solicitudes"][0]["riesgo"] == riesgo["id"]
    assert datos["resumen_ejecutivo"]["decision"] and datos["resumen_ejecutivo"]["comentario_general"]
    assert datos["resumen_ejecutivo"]["origen_comentario"] == "plantilla"        # sin modelo para el comentario
    # informe: el dashboard HTML queda junto al JSON
    [html] = glob.glob(os.path.join(os.path.dirname(ruta), "dashboard_*.html"))
    with open(html, encoding="utf-8") as f:
        assert "Resumen ejecutivo" in f.read()


def _embedding_del_indice():
    """Ruta del modelo de embeddings tal como la guardó el manifiesto del índice, si el índice corresponde a la KB actual (misma firma, sin distinguir
    mayúsculas en la ruta: en Windows la unidad puede venir como «c:» o «C:» según la terminal); None si no corresponde."""
    rutas = config.rutas_indice("bge-m3")
    manifiesto = vector_db_manager._leer_manifest(rutas["manifest"]) or {}
    firma = vector_db_manager._firma_indexado(config.DIRECTORIO_NORMATIVA, config.CHUNK_SIZE, config.CHUNK_OVERLAP,
                                              SimpleNamespace(model_name=config.EMBEDDING_MODEL_NAME_OR_PATH), por_articulos=True)
    if {**firma, "embedding": None} != {**manifiesto, "embedding": None}:
        return None
    if os.path.normcase(firma["embedding"]) != os.path.normcase(str(manifiesto.get("embedding"))):
        return None
    return manifiesto["embedding"]


def _recursos_reales() -> str:
    """'' si se puede correr con el índice y los modelos reales; si no, el motivo."""
    if os.environ.get("TESIS_PUNTA_A_PUNTA_REAL") != "1":
        return "prueba con índice real desactivada: exportá TESIS_PUNTA_A_PUNTA_REAL=1 para correrla (tarda unos minutos en CPU)"
    if not os.path.isdir(config.LOCAL_EMBEDDING_MODEL_PATH):
        return f"falta el modelo BGE-M3 en {config.LOCAL_EMBEDDING_MODEL_PATH} (python -m scripts.descargar_modelo)"
    rutas = config.rutas_indice("bge-m3")
    if not os.path.isfile(os.path.join(rutas["path"], "chroma.sqlite3")):
        return f"falta el índice de la KB en {rutas['path']} (python -m scripts.vector_db_manager --indexar)"
    if _embedding_del_indice() is None:
        return "el índice no corresponde a la KB actual (el test no reindexa): python -m scripts.vector_db_manager --indexar"
    try:
        from huggingface_hub import try_to_load_from_cache
        if not isinstance(try_to_load_from_cache(rag_components.RERANKER_MODEL_NAME, "config.json"), str):       # el pipeline lo baja a la caché por defecto
            return f"falta el reranker {rag_components.RERANKER_MODEL_NAME} en la caché de Hugging Face"
    except ImportError:
        return "falta huggingface_hub"
    return ""


@pytest.mark.skipif(bool(_recursos_reales()), reason=_recursos_reales() or "ok")
def test_punta_a_punta_con_indice_real(tmp_path, monkeypatch, llm_simulado, perfil_elegido):
    monkeypatch.setenv("HF_HUB_OFFLINE", "1")
    monkeypatch.setattr(config, "EMBEDDING_MODEL_NAME_OR_PATH", _embedding_del_indice())        # la misma cadena del manifiesto: el pipeline no reindexa
    ruta, datos = _correr(tmp_path, monkeypatch, config.DIRECTORIO_NORMATIVA)
    _validar_esquema(datos)
    assert len(datos["secciones"]) == 3
    for s in datos["secciones"]:
        assert 0 < len(s["fragmentos"]) <= 39 and all(f["norma"] in {f"NORM_0{i}" for i in range(1, 6)} for f in s["fragmentos"])
        assert all(f["articulo"] != "preambulo" for f in s["fragmentos"])
    assert len(llm_simulado["verificacion"].entradas) == sum(len(s["fragmentos"]) for s in datos["secciones"])
    assert glob.glob(os.path.join(os.path.dirname(ruta), "dashboard_*.html"))
