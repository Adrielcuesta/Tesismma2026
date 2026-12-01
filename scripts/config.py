# scripts/config.py
import os
import datetime
import certifi
import logging

logger = logging.getLogger(__name__)

# --- Configuración de Certificados SSL ---
try:
    os.environ['SSL_CERT_FILE'] = certifi.where()
    os.environ['REQUESTS_CA_BUNDLE'] = certifi.where()
except Exception as e_certifi:
    logger.warning(f"No se pudo establecer SSL_CERT_FILE/REQUESTS_CA_BUNDLE usando certifi: {e_certifi}")

from dotenv import load_dotenv

dotenv_path = os.path.join(os.path.dirname(__file__), os.pardir, '.env')
load_dotenv(dotenv_path)

if 'SSL_CERT_FILE' in os.environ:
    logger.info(f"Usando bundle de certificados de certifi en: {os.environ['SSL_CERT_FILE']}")

# --- Rutas del Proyecto ---
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
DATA_DIR = os.path.join(PROJECT_ROOT, "datos")
DIRECTORIO_BASE_CONOCIMIENTO = os.path.join(DATA_DIR, "BaseConocimiento")
# Normativa (NORM_01 a 05): se indexa y se recupera por similitud. Lineamientos (NORM_06, NORM_07 y criterios_empresa.json):
# es el método de la empresa, nunca se indexa. Nadie debe leer DIRECTORIO_BASE_CONOCIMIENTO directamente.
DIRECTORIO_NORMATIVA = os.path.join(DIRECTORIO_BASE_CONOCIMIENTO, "Normativa")
DIRECTORIO_LINEAMIENTOS = os.path.join(DIRECTORIO_BASE_CONOCIMIENTO, "Lineamientos")
DIRECTORIO_PROYECTO_ANALIZAR = os.path.join(DATA_DIR, "ProyectoAnalizar")
# PDFs subidos desde la app como Base de Conocimiento propia (nunca pisan DIRECTORIO_BASE_CONOCIMIENTO)
DIRECTORIO_BASE_CONOCIMIENTO_USUARIO = os.path.join(DATA_DIR, "BaseConocimiento_Usuario")
# Proyecto subido desde la app (nunca pisa DIRECTORIO_PROYECTO_ANALIZAR)
DIRECTORIO_PROYECTO_ANALIZAR_USUARIO = os.path.join(DATA_DIR, "ProyectoAnalizar_Usuario")
CHROMA_DB_PATH = os.path.join(DATA_DIR, "ChromaDB_V1")
# Firma de lo indexado (archivos + CHUNK_SIZE + embedding), junto a ChromaDB; si cambia, se reindexa
CHROMA_MANIFEST_PATH = CHROMA_DB_PATH + "_manifest.json"
# Índice de la KB ferroviaria, un chunk por artículo (el índice anterior no se toca)
CHROMA_DB_PATH_KB = os.path.join(DATA_DIR, "ChromaDB_KB_Ferroviaria")
CHROMA_COLLECTION_KB = "kb_ferroviaria_articulos"
CHROMA_MANIFEST_PATH_KB = CHROMA_DB_PATH_KB + "_manifest.json"
DIRECTORIO_RESULTADOS_BASE = os.path.join(DATA_DIR, "Resultados")
MODELOS_LOCALES_PATH = os.path.join(PROJECT_ROOT, "modelos_locales")
CACHE_DIR_HF = os.path.join(PROJECT_ROOT, ".cache", "huggingface_cache")

# --- Lógica de selección del modelo de Embeddings ---
DEFAULT_EMBEDDING_MODEL_HF_REPO_ID = 'BAAI/bge-m3'
MODEL_SAVE_SUBFOLDER = DEFAULT_EMBEDDING_MODEL_HF_REPO_ID.split('/')[-1]
LOCAL_EMBEDDING_MODEL_PATH = os.path.join(MODELOS_LOCALES_PATH, MODEL_SAVE_SUBFOLDER)

if os.path.exists(LOCAL_EMBEDDING_MODEL_PATH):
    EMBEDDING_MODEL_NAME_OR_PATH = LOCAL_EMBEDDING_MODEL_PATH
else:
    EMBEDDING_MODEL_NAME_OR_PATH = os.environ.get('EMBEDDING_MODEL_PATH', '').strip() or DEFAULT_EMBEDDING_MODEL_HF_REPO_ID

# --- Configuración de RAG y Embeddings ---
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 100
MAX_CHARS_PROYECTO = 15000  # legacy: solo lo usa el modo evaluación; el pipeline por secciones no trunca la oferta
# Largo máximo (en caracteres) del texto con el que se BUSCA en la base vectorial y se re-rankea.
# El análisis sigue recibiendo la descripción completa (hasta MAX_CHARS_PROYECTO); esto solo acota
# la consulta de recuperación. Las preguntas de evaluación miden entre 217 y 301 caracteres.
# Medido en una CPU sin GPU, con el mismo proyecto (56.458 caracteres, truncado a 15.000):
#   1500 caracteres  -> búsqueda ~70 s  (análisis completo ~2 min),  relevancia máx. del re-ranker ~11 %
#   15000 caracteres -> búsqueda ~11 min (análisis completo ~12,5 min), relevancia máx. del re-ranker ~89 %
# Se deja el valor completo por defecto (mejor evidencia); bajarlo a 1500 si se prioriza la velocidad.
MAX_CHARS_CONSULTA_RECUPERACION = 15000
RECREAR_DB = False
MAX_PAGES_TO_CHECK_FOR_INDEX = 5

# --- Chunker de la KB por artículos ---
VERSION_CHUNKER_ARTICULOS = 1
MAX_CHARS_ARTICULO = 3000
# Una línea (normalizada, sin dígitos) repetida en al menos esta fracción de páginas es encabezado/pie
UMBRAL_ENCABEZADO = 0.5

# --- Análisis de la oferta por sección ---
# True: la oferta se divide en secciones y cada una se analiza contra el índice por artículos
USAR_KB_ARTICULOS = True
# Tope de caracteres de una sección (se agrupan subsecciones contiguas sin cruzar capítulos)
SECTION_MAX_CHARS = 2500
# Largo máximo del texto con el que se busca en la KB para cada sección
SECTION_QUERY_MAX_CHARS = 1500
# Fragmentos recuperados por sección antes del re-ranking, y cuántos se conservan después
K_RECUPERACION = 20
TOP_N_POR_SECCION = 4
# Recuperación por subsección (activa): cada subsección de al menos MIN_CHARS_SUBSECCION caracteres busca con su
# propio texto (K_SUBSECCION -> reranker -> TOP_N_SUBSECCION) y los fragmentos se unen por (norma, artículo)
# quedándose con los TOPE_FRAGMENTOS_SECCION de mayor score
RECUPERACION_POR_SUBSECCION = True
SUBSECTION_QUERY_MAX_CHARS = 800
K_SUBSECCION = 10
# Recuperación de candidatos: "densa" (embeddings) o "hibrida" (densa + BM25 fusionadas con Reciprocal Rank Fusion). Se adopta la
# híbrida solo si el diagnóstico (experimentos.diagnostico_recuperacion hibrida) cumple la regla fijada de antemano: mejora el Recall@artículo
# sumado de P1 y P2 sin perder ninguna trampa que la densa recuperaba.
RECUPERACION = "densa"
RRF_K = 60   # constante estándar de la literatura; sin pesos que ajustar
TOP_N_SUBSECCION = 5
# Modo verificación: además del top TOP_N_SUBSECCION del reranker, cada subsección conserva los TOP_DENSA_SUBSECCION primeros de la densa
# (el reranker baja de puesto artículos que la densa tenía entre los primeros). Unión medida con experimentos.diagnostico_recuperacion recorte.
TOP_DENSA_SUBSECCION = 5
# Consultas por oración (modo verificación), ENCENDIDAS para la prueba B5: cada oración con algún dígito de la subsección (segmentada con numerar_oraciones) se busca
# sola en la densa, sin reranker, y sus ORACIONES_N primeros artículos se suman detrás de los de la base, por puesto y sin repetir los de la base, con un
# cupo propio de ORACIONES_CUPO artículos por sección. Solo texto de la oferta. Misma función que usa experimentos.diagnostico_recuperacion recorte.
ORACIONES_CIFRAS = True
ORACIONES_N = 2
ORACIONES_CUPO = 8
TOPE_FRAGMENTOS_SECCION = 12
MIN_CHARS_SUBSECCION = 150
# Evaluador de evidencia CRAG por sección (solo informa): apagado por defecto, el código se conserva
USAR_CRAG = False
# "verificacion": una llamada por fragmento recuperado (veredicto Incumple/Revisar/Cumple/No aplica) y redacción de los
# Incumple y Revisar. "lista": una llamada por sección que devuelve la lista de riesgos (la usa la condición sin_rag)
MODO_GENERACION = "verificacion"
# Máximo de fragmentos que se verifican por sección (sin preámbulos)
VERIFICAR_TOPE = 25
# Perfiles de recuperación del modo verificación (scripts.recuperar --perfil-recuperacion). "local" es la configuración de arriba (la del pipeline, sin cambios);
# "amplio" es union_k20_oraciones_cifras_N2 del diagnóstico (experimentos.diagnostico_recuperacion recorte): K=20, 5 de la densa + 8 del reranker, tope 30, oraciones
# con cifras N=2 y cupo 10. Experimento "sin límite de hardware": solo se usa para generar la recuperación que luego se verifica en la nube.
PERFIL_RECUPERACION_DEFECTO = "local"
PERFILES_RECUPERACION = {
    "local": {"K_SUBSECCION": K_SUBSECCION, "TOP_DENSA_SUBSECCION": TOP_DENSA_SUBSECCION, "TOP_N_SUBSECCION": TOP_N_SUBSECCION, "VERIFICAR_TOPE": VERIFICAR_TOPE,
              "ORACIONES_CIFRAS": ORACIONES_CIFRAS, "ORACIONES_N": ORACIONES_N, "ORACIONES_CUPO": ORACIONES_CUPO},
    "amplio": {"K_SUBSECCION": 20, "TOP_DENSA_SUBSECCION": 5, "TOP_N_SUBSECCION": 8, "VERIFICAR_TOPE": 30,
               "ORACIONES_CIFRAS": True, "ORACIONES_N": 2, "ORACIONES_CUPO": 10},
    # «elegido»: la recuperación que sale de la curva (experimentos.diagnostico_recuperacion curva, 2026-11-14); la comparten todos los LLM de la reevaluación.
    # Solo denso (BGE-M3, K=10, sin reranker en la selección) + oraciones N=2 con cupo 15, sin tope: 28/30 trampas y 721 pares sobre P1+P2 (v1: 24/30 y 516).
    # VERIFICAR_TOPE = 39, el mayor tamaño de la base de una sección en ese punto: el pipeline reproduce exactamente lo medido en la curva.
    "elegido": {"EMBEDDING_BACKEND": "bge-m3", "K_SUBSECCION": 10, "TOP_DENSA_SUBSECCION": 10, "TOP_N_SUBSECCION": 0, "VERIFICAR_TOPE": 39,
                "ORACIONES_CIFRAS": True, "ORACIONES_N": 2, "ORACIONES_CUPO": 15},
}
PERFIL_ELEGIDO_CARGADO = True

# Embedding con el que se indexa la KB y se busca (scripts.embeddings.BACKENDS): bge-m3 es el de v1 y conserva sus rutas; cada otro backend tiene su propio índice,
# separado del de BGE-M3, que no se toca. Un perfil de recuperación puede cambiarlo (clave EMBEDDING_BACKEND).
EMBEDDING_BACKEND = "bge-m3"


def rutas_indice(backend: str = None) -> dict:
    """{'path', 'collection', 'manifest'} del índice de la KB por artículos para el backend de embeddings (por defecto EMBEDDING_BACKEND)."""
    backend = backend or EMBEDDING_BACKEND
    if backend == "bge-m3":
        return {"path": CHROMA_DB_PATH_KB, "collection": CHROMA_COLLECTION_KB, "manifest": CHROMA_MANIFEST_PATH_KB}
    ruta = f"{CHROMA_DB_PATH_KB}_{backend}"
    return {"path": ruta, "collection": f"{CHROMA_COLLECTION_KB}_{backend.replace('-', '_')}", "manifest": ruta + "_manifest.json"}
# Líneas más cortas que esto (normalizadas, sin dígitos) no se quitan como encabezado/pie en la oferta:
# "Página 3 de 9" (9) sí se quita; unidades de tablas como "1.600 mm" (4) se conservan
MIN_LARGO_ENCABEZADO_OFERTA = 6
# La sección "Introducción" (texto previo al primer encabezado) no se recupera ni se genera; se lista en el informe con 0 riesgos
EXCLUIR_INTRODUCCION = True
# False: no se puntúa cada riesgo contra la evidencia (507 s en P1 y no discrimina); respaldo_base_conocimiento queda en None (el dashboard muestra N/D)
CALCULAR_RESPALDO = False

# --- Configuración para el Re-ranker ---
USE_RERANKER = True
K_RETRIEVED_DOCS_BEFORE_RERANK = 50
RERANKER_TOP_N = 4
# Tokens máximos por par (consulta, fragmento) que ve el cross-encoder; acota el costo del re-ranking en CPU
RERANKER_MAX_LENGTH = 512

# --- Configuración de Ollama (único modelo local: generación y evaluador de evidencia) ---
OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434").strip().rstrip("/")
OLLAMA_MODEL = "qwen3:8b"
OLLAMA_NUM_CTX = 16384
# Reproducibilidad: temperature=0 y esta semilla en todas las llamadas a ChatOllama
OLLAMA_SEED = 42
# Tope de tokens de salida (num_predict) por llamada: verificación y clasificación 1024, comentario general 400.
# Sin tope, con format JSON el modelo puede quedar generando hasta llenar el contexto. Las listas del modo lista no lo usan.
OLLAMA_NUM_PREDICT = 1024
OLLAMA_NUM_PREDICT_COMENTARIO = 400
# Modo lista (sin_rag, rag_seccion): la lista de riesgos de una sección es más larga que un JSON de verificación.
OLLAMA_NUM_PREDICT_LISTA = 2048
# Timeout (s) por llamada a Ollama; si se agota o la respuesta se corta por num_predict: un reintento y luego se descarta el par.
OLLAMA_TIMEOUT_S = 240
# Prueba controlada: razonamiento de Qwen3 SOLO en las llamadas de verificación (redacción y resumen siguen sin él).
# Muestreo recomendado por Qwen para thinking; misma semilla.
THINKING_VERIFICACION = False
VERIF_TEMPERATURE = 0.6
VERIF_TOP_P = 0.95
VERIF_TOP_K = 20
# Fecha que ve el modelo al verificar vigencias y plazos (AAAA-MM-DD); por defecto, la del día
FECHA_REFERENCIA = os.environ.get("FECHA_REFERENCIA", "").strip() or datetime.date.today().isoformat()
# KV q8_0 y flash attention son variables del SERVIDOR de Ollama (no se fijan por request):
# arrancarlo con OLLAMA_KV_CACHE_TYPE=q8_0 y OLLAMA_FLASH_ATTENTION=1.
OLLAMA_KV_CACHE_TYPE = "q8_0"
OLLAMA_FLASH_ATTENTION = "1"

# --- Experimento en la nube (scripts/nube.py): verificación y clasificación con un modelo grande, solo diagnóstico ---
# Perfiles del proveedor genérico "openai_compatible"; la clave se lee del .env (nunca se escribe acá).
PERFILES_NUBE = {
    "deepinfra": {"base_url": "https://api.deepinfra.com/v1/openai", "api_key_env": "DEEPINFRA_API_KEY"},
    "groq": {"base_url": "https://api.groq.com/openai/v1", "api_key_env": "GROQ_API_KEY"},
}
NUBE_PROVEEDOR = "deepinfra"
NUBE_MODELO = "Qwen/Qwen3-32B"
NUBE_CONCURRENCIA = 8          # secciones en paralelo (los pares de una sección siguen en orden)
NUBE_MAX_REINTENTOS = 20         # ante 429 o 5xx el cliente respeta retry-after y espera con backoff exponencial
NUBE_TIMEOUT_S = 240
NUBE_MAX_TOKENS = 1024         # igual que OLLAMA_NUM_PREDICT
NUBE_MAX_TOKENS_THINKING = 8192
# USD por millón de tokens. Un modelo que no figure acá no arranca.
PRECIOS_NUBE = {
    "Qwen/Qwen3-32B": {"entrada": 0.08, "salida": 0.28},
    "Qwen/Qwen3-235B-A22B-Instruct-2507": {"entrada": 0.09, "salida": 0.55},
    "qwen/qwen3.8-27b": {"entrada": 0.80, "salida": 4.00},
    "deepseek-ai/DeepSeek-V3.2": {"entrada": 0.26, "salida": 0.38},     # juez externo de precisión (evaluacion/juez.py)
    "openai/gpt-oss-120b": {"entrada": 0.037, "salida": 0.17},          # DeepInfra, página del modelo (2026-11-14); los tokens de razonamiento se cobran como salida
}
# Modelos con razonamiento que no se puede apagar: no se les manda enable_thinking; el esfuerzo va en un mensaje de sistema (DeepInfra: «Reasoning: low|medium|high»)
# y max_tokens es el de razonamiento (el razonamiento consume del mismo tope que el JSON).
NUBE_MODELOS_RAZONAMIENTO_FIJO = {"openai/gpt-oss-120b": "Reasoning: low"}
# Tokens por par (promedio de P1-P4, 960 pares con la recuperación de v1; incluye verificación y clasificación) medidos con Qwen3-32B en la nube: (entrada, salida).
# Solo para la estimación previa de costo (scripts.nube --estimar). Con razonamiento fijo se usa la medida con razonamiento: es una cota superior para esfuerzo bajo.
NUBE_TOKENS_POR_PAR = {"sin_razonamiento": (3457, 345), "con_razonamiento": (5085, 1867)}
PRESUPUESTO_JUEZ_USD = 1.0  # tope de gasto de una corrida del juez

# --- Backends de embeddings alternativos a BGE-M3 (scripts/embeddings.py; solo la curva de recuperación y, luego, el perfil «elegido») ---
EMBEDDING_MODELOS = {"qwen3-local": "qwen3-embedding:4b", "deepinfra": "Qwen/Qwen3-Embedding-8B", "gemini": "gemini-embedding-2"}
EMBEDDING_DIM_GEMINI = 3072
# USD por millón de tokens (cota superior para la estimación previa: Gemini es gratis en el nivel gratuito). La clave se lee del .env (nunca acá).
PRECIOS_EMBEDDING_USD_M = {"deepinfra": 0.01, "gemini": 0.20, "Qwen/Qwen3-Embedding-4B": 0.02}
EMBEDDING_CHARS_POR_TOKEN = 3.5
# Pausa (segundos) entre solicitudes HTTP a Gemini; 0 = ninguna. Con la clave gratuita (unos 100 textos por minuto, dato de terceros, a verificar en AI Studio) y lotes de 20,
# 12 s entre solicitudes es el mínimo que respeta ese límite. La curva la pisa con --pausa-gemini.
GEMINI_PAUSA_S = float(os.environ.get("GEMINI_PAUSA_S", "0") or 0)
# Instrucción que se antepone SOLO a la consulta en los modelos Qwen3-Embedding (qwen3-local y deepinfra)
INSTRUCCION_CONSULTA_EMBEDDING = ("Instruct: Given a passage from a technical bid for railway workshop machinery installation, "
                                  "retrieve the internal regulation article that the passage must comply with\nQuery: ")
PRESUPUESTO_USD = 1.5       # tope de gasto acumulado de una corrida: al alcanzarlo se guarda lo hecho y se detiene

# --- Configuración de LLMs ---
LLM_MODELS = {
    # --- Modelo del MVP (app.py): gpt-oss-120b con el perfil de recuperación elegido; el clave del .env es DEEPINFRA_API_KEY ---
    "openai/gpt-oss-120b": {
        "provider": "deepinfra",
        "display_name": "gpt-oss-120b (DeepInfra, perfil elegido)",
        "api_key_env": "DEEPINFRA_API_KEY"
    },
    # --- Modelos disponibles ---
    "gemini-3.5-flash": {
        "provider": "google",
        "display_name": "Gemini 3.5 Flash (Gratuito - Recomendado)",
        "api_key_env": "GEMINI_API_KEY"
    },
    "llama-3.3-70b-versatile": {
        "provider": "groq",
        "display_name": "Llama 3.3 70B vía Groq (Gratuito)",
        "api_key_env": "GROQ_API_KEY"
    },
    OLLAMA_MODEL: {
        "provider": "ollama",
        "display_name": "Qwen3 8B (Local, sin costo)"
    },
    "mistral-large-latest": {
        "provider": "mistral",
        "display_name": "Mistral Large  (Suscripción Requerida)",
        "api_key_env": "MISTRAL_API_KEY"
    },
    "gpt-4o": {
        "provider": "openai",
        "display_name": "OpenAI GPT-4o (Suscripcion Requerida)",
        "api_key_env": "OPENAI_API_KEY"
    },
    "deepseek-chat": {
        "provider": "openai_compatible",
        "display_name": "DeepSeek Chat (Suscripción Requerida)",
        "api_key_env": "DEEPSEEK_API_KEY",
        "base_url": "https://api.deepseek.com/v1"
    },
    "qwen-plus": {
        "provider": "openai_compatible",
        "display_name": "Qwen Plus (Alibaba) (Suscripción Requerida)",
        "api_key_env": "QWEN_API_KEY",
        "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1"
    },
    "command-r-plus": {
        "provider": "cohere",
        "display_name": "Cohere Command R+ (Suscripción Requerida)",
        "api_key_env": "COHERE_API_KEY"
    }
}

# --- MVP (app.py): perfil de recuperación y modelos que ofrece la interfaz; el primero es el modelo por defecto, el local queda como opción ---
PERFIL_APP_DEFECTO = "elegido"
MODELO_APP_DEFECTO = "openai/gpt-oss-120b"
MODELOS_APP = (MODELO_APP_DEFECTO, OLLAMA_MODEL)

# --- Información de la Tesis ---
INFO_TESIS = {
    "titulo_tesis_h1": "TESIS FIN DE MAESTRÍA",
    "titulo_tesis_h2": "Innovación en entornos empresariales",
    "titulo_tesis_h3": "Sistemas RAG para la Optimización de la Gestión de Proyectos y Análisis Estratégico.",
    "app_subtitle_h4": "ANALIZADOR DE RIESGOS CON IA.",
    "alumno": "Adriel J. Cuesta",
    "institucion_line1": "ITBA - Instituto Tecnológico Buenos Aires",
    "institucion_line2": "Maestría en Management & Analytics",
    "github_repo_url": "https://github.com/Adrielcuesta/tesismma2026"
}

# --- Funciones de Inicialización ---
def inicializar_directorios_datos():
    directorios_a_crear = [
        DIRECTORIO_NORMATIVA, DIRECTORIO_LINEAMIENTOS, DIRECTORIO_BASE_CONOCIMIENTO_USUARIO, DIRECTORIO_PROYECTO_ANALIZAR,
        DIRECTORIO_PROYECTO_ANALIZAR_USUARIO, CHROMA_DB_PATH, DIRECTORIO_RESULTADOS_BASE, MODELOS_LOCALES_PATH, CACHE_DIR_HF
    ]
    try:
        for dir_path in directorios_a_crear:
            os.makedirs(dir_path, exist_ok=True)
        return True
    except OSError as e:
        logger.error(f"Error al crear directorios: {e}")
        return False