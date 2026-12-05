<p align="center">
  <img src="static/images/logo_itba_rag.png" alt="Logo Proyecto RAG ITBA" width="250"/>
</p>
<h1 align="center">Análizador de riesgos con IA</h1>
<p align="center">
  <strong>ITBA - Instituto Tecnológico Buenos Aires</strong><br>
  <strong>Maestría en Management & Analytics</strong><br>
  <strong>Alumno: Adriel J. Cuesta</strong>
</p>

Repositorio: [https://github.com/Adrielcuesta/tesismma2026](https://github.com/Adrielcuesta/tesismma2026)

## Qué problema resuelve

La revisión e identificación de riesgos en una oferta técnica es un proceso que requiere de mucho tiempo que lo hacen pocos especialistas de manera maunal. Los asistentes de IA de uso general no sirven para esto porque no conocen la normativa de la empresa ni permiten auditar sus conclusiones. Este sistema hace una primera revisión auditable e identifica los posibles riesgos para que sean evaluados por un experto. La solución contrasta cada sección de la oferta solo con los artículos que le aplican y entrega una lista de riesgos priorizada, en la que cada riesgo trae la cita textual de la oferta y el artículo que lo respalda, con la clase, el nivel, el responsable y la solicitud al oferente calculados por reglas fijas según los criterios de la propia empresa.

## Arquitectura

```mermaid
flowchart LR
    O[Oferta<br>PDF o DOCX] --> I[Ingesta<br>secciones y oraciones O1…]
    N[(Normativa<br>NORM_01–05)] --> X[Índice<br>388 artículos → 410 fragmentos<br>BGE-M3 + ChromaDB]
    I --> R[Recuperación sin LLM<br>densa por subsección<br>+ oraciones con cifras]
    X --> R
    R --> V[LLM 1: verificador<br>1 llamada por par<br>sección-artículo]
    V -- Cumple / No aplica --> D1[descartado]
    V -- Incumple / Revisar --> C{¿Cita oraciones<br>válidas de la oferta?}
    C -- no --> D2[descartado<br>sin respaldo]
    C -- sí --> L2[LLM 2: clasificador<br>extrae hechos]
    G[(Lineamientos<br>NORM_06 / NORM_07<br>criterios_empresa.json)] --> L2
    L2 -- CUMPLE / NO_APLICA --> D3[descartado]
    L2 -- desvío / excepción /<br>información faltante --> M[Motor de reglas<br>clase, nivel, responsable,<br>solicitud y plazo]
    G --> M
    M -- información faltante fuera del<br>Art. 2.6 o exigible después --> D3
    L2 -- no decidible<br>ALERTA, Art. 2.9 --> A[Alertas a revisar]
    M -- las cifras extraídas<br>no dan brecha --> A
    V -. sin respuesta .-> A
    L2 -. sin respuesta .-> A
    M --> INF[Informe<br>JSON + dashboard HTML]
    A --> INF
```

Las flechas siguen al código: la validación de citas es `rag_components.procesar_verificacion` (descarta IDs de oración inexistentes y los Incumple / Revisar sin oraciones); los descartes y las alertas posteriores al LLM 2 salen de `clasificacion.procesar_clasificacion`, y las alertas por pares sin respuesta (tiempo agotado), de `main._verificar_seccion`. Los descartes quedan en el registro técnico del JSON, no en el informe.

- **El LLM juzga, el código calcula.** El modelo decide el veredicto, extrae datos y redacta; la clase, la probabilidad, el nivel, la estrategia, el responsable, la categoría RBS, el umbral, la solicitud y el plazo los calcula `scripts/motor_riesgos.py` con los parámetros de `criterios_empresa.json`. Cambiar de empresa es cambiar la carpeta `Lineamientos/`, sin tocar código.
- **Auditabilidad.** El modelo devuelve IDs de oraciones y de artículos, no copia texto; al informe solo llegan riesgos y alertas con cita de la oferta y artículo de la normativa.
- **Separación de fuentes.** Solo la normativa se indexa. Los lineamientos nunca se indexan ni van completos en un prompt, y la carpeta `evaluacion/` (ground truth) nunca entra al índice ni a un prompt.
- **Configuración de producción:** recuperación con el perfil `elegido` y `openai/gpt-oss-120b` (DeepInfra, esfuerzo de razonamiento bajo) para verificar y clasificar. El mismo pipeline corre 100 % local con `qwen3:8b` en Ollama.

El detalle de cada etapa (módulo, entrada, salida, formato y parámetros congelados) está en [docs/PIPELINE.md](docs/PIPELINE.md); los datos, en [docs/DATOS.md](docs/DATOS.md).

## Estructura del repositorio

```plaintext
tesismma2026/
├── README.md
├── app.py                  # MVP web (Flask); --demo muestra resultados guardados sin llamar a modelos
├── requirements.txt, requirements-experimentos.txt, Dockerfile, .dockerignore, .env.example, .gitignore
├── scripts/                # EL PIPELINE
│   ├── config.py           # parámetros, rutas, perfiles de recuperación y modelos
│   ├── document_utils.py   # ingesta: texto, secciones, oraciones, chunker por artículo
│   ├── vector_db_manager.py, embeddings.py      # índice ChromaDB y embeddings
│   ├── recuperar.py, rag_components.py, huella_recuperacion.py   # recuperación, prompts y cadenas
│   ├── main.py             # orquestador (verificación por sección, guardado)
│   ├── nube.py             # verificación y clasificación con un modelo en la nube
│   ├── run_oferta.py       # corrida local desde consola
│   ├── schemas.py, lineamientos.py, clasificacion.py, motor_riesgos.py, comentario.py
│   ├── report_utils.py, dashboard_generator.py, costo.py, descargar_modelo.py
│   └── correr_final_*.ps1, correr_reeval_*.ps1  # corridas de v1 y de la recuperación elegida
├── evaluacion/             # EVALUACIÓN
│   ├── evaluar.py, externas.py, p5.py           # evaluación determinista contra el ground truth
│   ├── tabla_comparativa.py, generalizacion.py, elegir_json.py
│   ├── preparar_extras.py, aplicar_etiquetas.py, estabilidad.py
│   ├── diagnostico_sin_clasificacion.py, verificar_gt_literal.py, diff_trampas.py, oferta_texto.py
│   ├── verificar_reproduccion.py, cerrar_evaluacion.ps1, build_gt_v3.py
│   ├── config_*.json       # qué JSON de resultados entra en cada tabla
│   ├── ground_truth_v3.csv, espejos_conformes.csv, *_P5.*, P6–P12_{trampas,conformes}_v2.csv
│   ├── diagnosticos/       # etiquetas de los extras y diagnósticos vigentes
│   └── resultados_finales/, resultados_reeval/, resultados_p5/, resultados_p6p12/   # tablas y gráficos
├── experimentos/           # lo que se usó para decidir y no es pipeline (ver su README)
├── tests/                  # pytest (incluye test_punta_a_punta.py, sin modelos)
├── docs/                   # PIPELINE.md, DATOS.md, INVENTARIO.md, VERIFICACION.md, prompts/
├── static/images/          # imágenes del MVP y del dashboard
└── datos/                  # normativa, lineamientos, ofertas P1–P12 y solo las corridas oficiales (ver docs/DATOS.md)
```

## Instalación

Requisitos: Python 3.12 (el que usan el entorno de desarrollo y el `Dockerfile`) y Git. En Windows, si `pip` falla al compilar, instalar las Microsoft C++ Build Tools.

```powershell
git clone https://github.com/Adrielcuesta/tesismma2026.git
cd tesismma2026
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1          # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env               # completar solo las claves que se vayan a usar; .env no se versiona
```

`requirements.txt` fija todas las versiones, incluidas las dependencias transitivas, y alcanza para el pipeline, la evaluación, el MVP y los tests. Ragas y `datasets` solo los usa `experimentos/evaluate_rag.py` (legado): para correrlo, `pip install -r requirements-experimentos.txt`.

- **Local (sin costo de API):** instalar [Ollama](https://ollama.com/download), bajar el modelo con `ollama pull qwen3:8b` y arrancar el servidor con `OLLAMA_KV_CACHE_TYPE=q8_0` y `OLLAMA_FLASH_ATTENTION=1`. No hace falta ninguna clave en `.env`.
- **Nube (configuración de producción):** cargar `DEEPINFRA_API_KEY` en `.env`. Cada corrida tiene un tope de gasto (`PRESUPUESTO_USD` en `scripts/config.py`).
- **Embeddings:** BGE-M3 se descarga de Hugging Face la primera vez, o se toma de `modelos_locales/bge-m3` si existe (`python -m scripts.descargar_modelo` lo descarga ahí).

## Uso rápido

```powershell
# 1. Indexar la normativa (una vez)
python -m scripts.vector_db_manager --indexar

# 2. Correr una oferta: recuperación (sin LLM) + verificación y clasificación en la nube
python -m scripts.recuperar datos\ProyectoAnalizar\P1_oferta_TBP01.pdf --perfil-recuperacion elegido
python -m scripts.nube --reusar-recuperacion <json_de_recuperacion> --pdf datos\ProyectoAnalizar\P1_oferta_TBP01.pdf --modelo openai/gpt-oss-120b --estimar   # pares y costo, sin API
python -m scripts.nube --reusar-recuperacion <json_de_recuperacion> --pdf datos\ProyectoAnalizar\P1_oferta_TBP01.pdf --modelo openai/gpt-oss-120b
#    (en local, con qwen3:8b y los mismos pares: python -m scripts.run_oferta <oferta> --reusar-recuperacion <json_de_recuperacion>)

# 3. Evaluar (sin API)
python -m evaluacion.evaluar --resultado <json_de_resultados> --oferta P1
python -m evaluacion.tabla_comparativa --config evaluacion\config_p6p12.json
python -m evaluacion.generalizacion
python -m evaluacion.verificar_reproduccion      # todas las tablas frente al histórico

# 4. MVP
python app.py              # http://127.0.0.1:8080  (necesita el índice, BGE-M3 y la clave de DeepInfra u Ollama)
python app.py --demo       # http://127.0.0.1:8080/demo  (resultados guardados; no llama a ningún modelo ni a la red)

# Tests
python -m pytest tests/
```

**MVP en modo normal.** Analiza una oferta con el perfil de recuperación `elegido` (`config.PERFIL_APP_DEFECTO`) y ofrece dos modelos: gpt-oss-120b (por defecto, requiere `DEEPINFRA_API_KEY`) y `qwen3:8b` local (requiere Ollama). Necesita el índice construido (paso 1) y el modelo BGE-M3: si no está en `modelos_locales/`, la app lo descarga al arrancar.

**MVP en modo demo.** Lista los JSON de análisis guardados en `datos/Resultados/<oferta>/` (★ marca los del perfil `elegido`), muestra la decisión de aceptabilidad y la lista de riesgos priorizada (nivel, clase, cita de la oferta, norma y artículo, responsable, solicitud al oferente y plazo) y abre el dashboard completo, generado en una carpeta temporal. No descarga el modelo de embeddings y deshabilita el análisis. También se activa con `MVP_DEMO=1` (por ejemplo, con gunicorn).

**Docker.** El `Dockerfile` no se probó en esta versión. `docker build -t analizador-riesgos .` y `docker run -p 8080:8080 --env-file .env analizador-riesgos`. Para el modo demo dentro del contenedor, agregar `-e MVP_DEMO=1`. La imagen no incluye `datos/Resultados/` (ver `.dockerignore`): para el demo hay que montarla como volumen.

## Resultados principales

La evaluación tiene tres etapas:
- **Ajuste** (P1–P2): con estas ofertas se ajustaron prompts, recuperación y reglas.
- **Validación** (P3–P4): con estas se eligió la configuración y el modelo.
- **Prueba** (P5, prueba ciega, y P6–P12, prueba externa con ofertas generadas con ChatGPT): una sola corrida con la configuración congelada.

Configuración elegida (perfil `elegido` + gpt-oss-120b, esfuerzo de razonamiento bajo), la misma en las cuatro filas. Las cifras son las de [evaluacion/resultados_p6p12/generalizacion.md](evaluacion/resultados_p6p12/generalizacion.md), que genera `python -m evaluacion.generalizacion` con `evaluar()` sobre los JSON de `evaluacion/config_reeval.json` (P1–P4), `config_p5.json` (P5) y `config_p6p12.json` (P6–P12). Coinciden con las filas «gpt-oss-120b esfuerzo bajo (elegida)» de los `tabla_comparativa.csv` de cada conjunto.

| Etapa | Recall estricto (IC 95 %) | Falsas alarmas sobre casos conformes (IC 95 %) | Precisión (IC 95 %) |
|---|---|---|---|
| Ajuste, P1–P2 | 24/30 (80 %; 63 %–90 %) | 3/60 (5 %; 2 %–14 %) | 45/110 (41 %; 32 %–50 %) |
| Validación, P3–P4 | 23/30 (77 %; 59 %–88 %) | 3/60 (5 %; 2 %–14 %) | 32/76 (42 %; 32 %–53 %) |
| Prueba ciega, P5 | 8/11 (73 %; 43 %–90 %) | 1/13 (8 %; 1 %–33 %) | 20/50 (40 %; 28 %–54 %) |
| Prueba externa, P6–P12 | 55/105 (52 %; 43 %–62 %) | 19/166 (11 %; 7 %–17 %) | 120/376 (32 %; 27 %–37 %) |

P1–P2 se usaron para ajustar y P3–P4 para elegir la configuración; sus cifras son optimistas por construcción. Recall estricto: la trampa cuenta si una brecha cita su frase y su artículo (o uno equivalente). Precisión (columna «Precisión humana» de las tablas): (trampas encontradas + extras etiquetados como válidos) / brechas. Los extras se etiquetaron con asistencia de un LLM, con criterios definidos por el autor; en P6–P12 la cifra usa el criterio estricto (DUDOSA = no válida; con el amplio, como sensibilidad, sería 177/376, 47 %). En P1–P5 no quedó registro separado de los casos dudosos (la columna `valido` tiene solo sí/no), así que su precisión no se puede desagregar en estricta y amplia ni se compara directamente con la de P6–P12. Detalle en [docs/DATOS.md](docs/DATOS.md#etiquetado-de-los-extras-precisión).

<p align="center"><img src="evaluacion/resultados_p6p12/grafico_g_generalizacion.png" alt="Generalización de la configuración elegida" width="800"/></p>

Tablas completas (se regeneran con `python -m evaluacion.tabla_comparativa --config <config>`):
- Primera versión (v1), P1–P4, por modelo y frente a la línea de base sin RAG: [evaluacion/resultados_finales/tabla_comparativa.md](evaluacion/resultados_finales/tabla_comparativa.md) y [comparacion_sin_rag.md](evaluacion/resultados_finales/comparacion_sin_rag.md) (`config_final.json`).
- Reevaluación con la recuperación elegida, P1–P4, todos los modelos sobre los mismos pares: [evaluacion/resultados_reeval/tabla_comparativa.md](evaluacion/resultados_reeval/tabla_comparativa.md) (`config_reeval.json`).
- Prueba ciega P5: [evaluacion/resultados_p5/tabla_comparativa.md](evaluacion/resultados_p5/tabla_comparativa.md) (`config_p5.json`).
- Prueba externa P6–P12: [evaluacion/resultados_p6p12/tabla_comparativa.md](evaluacion/resultados_p6p12/tabla_comparativa.md) (`config_p6p12.json`).
- Experimentos de diseño (curva de recuperación, embeddings, juez LLM, v2 descartada): [experimentos/README.md](experimentos/README.md).

**Reproducción.** `python -m evaluacion.verificar_reproduccion` regenera todas las tablas a partir de los JSON de `datos/Resultados/` y las compara con las guardadas en el histórico; el resultado está en [docs/VERIFICACION.md](docs/VERIFICACION.md). No llama a ningún modelo.

## Limitaciones

- Ofertas y ground truth sintéticos: el recall mide trampas sembradas, no incumplimientos reales de ofertas de mercado.
- El recall cae con ofertas generadas con ChatGPT (P6–P12 frente a P1–P5) y la precisión se apoya en un etiquetado asistido por un LLM; la revisión del autor sobre una muestra está pendiente.
- No se hizo la prueba de sensibilidad con una base de conocimiento contrafactual.

## Histórico

Este repositorio contiene el pipeline, la evaluación y solo las corridas oficiales con las que se calculan las tablas. El histórico completo (todas las corridas de P1–P12, pruebas de humo, dashboards, registros de consola y diagnósticos intermedios) está en la rama `kb-ferroviaria`, tag `v1-historico-completo`:

```powershell
git fetch origin --tags
git checkout v1-historico-completo
```

El inventario de qué se movió, qué se sacó y por qué está en [docs/INVENTARIO.md](docs/INVENTARIO.md).

## Solución de problemas

- **`ModuleNotFoundError` al correr un script:** correrlo como módulo desde la raíz (`python -m scripts.nube …`, `python -m evaluacion.evaluar …`), no con la ruta del archivo.
- **Los modelos locales no responden / error de conexión a `localhost:11434`:** confirmar que Ollama esté corriendo (`http://localhost:11434` debe responder «Ollama is running») y que el modelo esté descargado (`ollama list`).
- **`DEEPINFRA_API_KEY` no encontrada:** revisar que `.env` exista en la raíz y que el nombre de la variable coincida.
- **El análisis se detiene por presupuesto:** `scripts.nube` guarda lo hecho al alcanzar `PRESUPUESTO_USD`; `--reintentar-fallidas` vuelve a llamar solo a los pares sin respuesta válida.

## Licencia

Todos los derechos reservados. El código y los datos se publican para la evaluación académica del trabajo final; para otro uso, contactar al autor.
