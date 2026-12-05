# Pipeline (v1 congelada)

Cada etapa indica el módulo, la entrada, la salida, el formato y los parámetros congelados. Los valores salen de `scripts/config.py`, salvo que se indique otra fuente.
La configuración de producción es la que evalúan las tablas finales: **recuperación con el perfil `elegido` + gpt-oss-120b (DeepInfra, «Reasoning: low»)** para verificar y clasificar. El mismo pipeline corre en local con `qwen3:8b` (Ollama).

```mermaid
flowchart LR
    A[Oferta PDF/DOCX] --> B[Ingesta<br/>secciones y oraciones O1…]
    K[(NORM_01–05)] --> I[Indexación<br/>1 fragmento por artículo<br/>BGE-M3 + ChromaDB]
    B --> R[Recuperación sin LLM<br/>perfil elegido]
    I --> R
    R --> V[LLM 1: verificación<br/>1 llamada por sección × artículo]
    V -- Incumple / Revisar --> C[LLM 2: clasificación<br/>criterios NORM_07]
    L[(NORM_06 / NORM_07<br/>criterios_empresa.json)] --> C
    C --> M[Motor de reglas<br/>clase, nivel, responsable,<br/>solicitud, plazo]
    L --> M
    M --> O[Informe JSON + dashboard HTML]
    O --> E[Evaluación<br/>contra ground truth]
```

## 1. Ingesta

| | |
|---|---|
| Módulo | `scripts/document_utils.py`: `extraer_texto_oferta`, `dividir_en_secciones`, `numerar_oraciones` (oferta); `cargar_kb_por_articulos`, `chunkear_norma_por_articulos` (KB) |
| Entrada | Oferta en `datos/ProyectoAnalizar/` (PDF con PyMuPDF o DOCX). Normas en `datos/BaseConocimiento/Normativa/` |
| Salida | Secciones numeradas de la oferta, cada una con sus oraciones con ID (`O1`, `O2`…). La KB, en fragmentos por artículo con metadatos (norma, artículo, título, página) |
| Formato | Estructuras en memoria (listas de diccionarios y `Document` de LangChain) |
| Parámetros | `SECTION_MAX_CHARS = 2500`; `EXCLUIR_INTRODUCCION = True` (el texto previo al primer encabezado no se analiza); `MIN_LARGO_ENCABEZADO_OFERTA = 6`; la oferta no se trunca. KB: `MAX_CHARS_ARTICULO = 3000`, `UMBRAL_ENCABEZADO = 0.5`, `VERSION_CHUNKER_ARTICULOS = 1` |

## 2. Indexación

| | |
|---|---|
| Módulo | `scripts/vector_db_manager.py` (`cargar_indice_kb`), `scripts/embeddings.py` |
| Comando | `python -m scripts.vector_db_manager --indexar` (`--resumen` muestra el resultado del chunker sin indexar) |
| Entrada | Solo `Normativa/` (NORM_01 a NORM_05). `Lineamientos/` nunca se indexa |
| Salida | `datos/ChromaDB_KB_Ferroviaria/` (colección `kb_ferroviaria_articulos`) y `datos/ChromaDB_KB_Ferroviaria_manifest.json` (firma de lo indexado: si cambia, se reindexa) |
| Parámetros | `EMBEDDING_BACKEND = "bge-m3"` (`BAAI/bge-m3`, en CPU). Se toma de `modelos_locales/bge-m3` si existe; si no, de Hugging Face (`scripts/descargar_modelo.py` la descarga) |
| Tamaño | 410 fragmentos (404 de artículos y 6 de preámbulo), 388 artículos (norma, artículo), 5 normas; un vector BGE-M3 por fragmento (contado con `document_utils.cargar_kb_por_articulos`) |

## 3. Recuperación (sin LLM)

| | |
|---|---|
| Módulo | `scripts/recuperar.py` (`aplicar_perfil`, `recuperar_secciones`) → `scripts/rag_components.py` (`recuperar_seccion`) |
| Comando | `python -m scripts.recuperar <oferta> --perfil-recuperacion elegido` |
| Entrada | Secciones de la oferta + índice de la KB |
| Salida | `datos/Resultados/<oferta>/recuperacion_elegido_<oferta>_<fecha_hora>.json` |
| Formato | JSON con `secciones[]` (id, títulos, `fragmentos[]` con norma, artículo y parte), `perfil`, parámetros, `embedding_backend` y `huella_pares` (sha256 de los pares verificados, `scripts/huella_recuperacion.py`) |
| Parámetros del perfil `elegido` (`PERFILES_RECUPERACION["elegido"]`) | `EMBEDDING_BACKEND = "bge-m3"`, `K_SUBSECCION = 10`, `TOP_DENSA_SUBSECCION = 10`, `TOP_N_SUBSECCION = 0`, `VERIFICAR_TOPE = 39`, `ORACIONES_CIFRAS = True`, `ORACIONES_N = 2`, `ORACIONES_CUPO = 15` |
| Otros parámetros | `RECUPERACION_POR_SUBSECCION = True`, `RECUPERACION = "densa"`, `SUBSECTION_QUERY_MAX_CHARS = 800`, `MIN_CHARS_SUBSECCION = 150`, `USAR_CRAG = False`. Reranker `BAAI/bge-reranker-v2-m3` (`rag_components.RERANKER_MODEL_NAME`, `RERANKER_MAX_LENGTH = 512`): con `TOP_N_SUBSECCION = 0` no cambia el conjunto recuperado; ordena y elige el fragmento de mayor puntaje por artículo |

Lógica: cada subsección busca con su propio texto (solo densa, K = 10); cada oración con cifras busca sola y suma sus 2 primeros artículos, con un cupo de 15 por sección; los artículos se unen por (norma, artículo) con el mayor puntaje y se cortan en 39 por sección.
El perfil se eligió con la curva de recuperación (`experimentos/`). El comentario del perfil en `config.py` registra 28/30 trampas y 721 pares sobre P1+P2, frente a 24/30 y 516 de v1.

## 4. Verificación (LLM 1)

| | |
|---|---|
| Módulo | `scripts/main.py` (`_verificar_seccion`); en la nube `scripts/nube.py`, que llama a las mismas funciones. Prompt: `rag_components.PROMPT_VERIFICACION_STR`; esquema: `schemas.VerificacionArticulo` |
| Entrada | Un par (sección, artículo): las oraciones numeradas de la sección + el texto del artículo |
| Salida | Veredicto `Incumple`, `Revisar`, `Cumple` o `No aplica`, los IDs de las oraciones en que se apoya y una explicación. El modelo devuelve IDs, no copia texto; las comparaciones numéricas las hace el código (`rag_components.procesar_verificacion`) |
| Formato | JSON validado con Pydantic; cada par queda en `registro_tecnico` |
| Parámetros en la nube (producción) | Modelo `openai/gpt-oss-120b` vía DeepInfra (`PERFILES_NUBE["deepinfra"]`); esfuerzo `"Reasoning: low"` en un mensaje de sistema (`NUBE_MODELOS_RAZONAMIENTO_FIJO`); `max_tokens = NUBE_MAX_TOKENS_THINKING = 8192` (`rag_components.get_llm_openai_compatible`); `temperature = 0` y `seed = OLLAMA_SEED = 42` (`nube.py`); `NUBE_TIMEOUT_S = 240`; `NUBE_MAX_REINTENTOS = 20`; `NUBE_CONCURRENCIA = 8` secciones en paralelo; tope de gasto `PRESUPUESTO_USD = 1.5` por corrida |
| Parámetros en local | `OLLAMA_MODEL = "qwen3:8b"`, `OLLAMA_NUM_CTX = 16384`, `temperature = 0`, `OLLAMA_SEED = 42`, `THINKING_VERIFICACION = False`, `OLLAMA_NUM_PREDICT = 1024`, `OLLAMA_TIMEOUT_S = 240` (un reintento; después, el par se descarta y queda como alerta) |

En la nube no se recupera de nuevo: `scripts.nube --reusar-recuperacion <json>` verifica exactamente los pares del JSON de recuperación y busca el texto de cada artículo en ChromaDB por metadatos, sin embeddings ni reranker.

## 5. Clasificación (LLM 2)

| | |
|---|---|
| Módulo | Prompt `rag_components.PROMPT_CLASIFICACION_STR` (texto en `docs/prompts/prompt_B4_clasificacion_NORM07.md`; `tests/test_clasificacion.py` verifica que coincidan); esquema `schemas.ClasificacionRiesgo`; validación `scripts/clasificacion.py`; lineamientos `scripts/lineamientos.py` |
| Entrada | Cada par `Incumple` o `Revisar` + solo los capítulos y artículos de NORM_07 que declara `criterios_empresa.json` (`texto_para_el_modelo`) |
| Salida | Veredicto `DESVIO`, `EXCEPCION_NO_ACREDITADA`, `INFORMACION_FALTANTE`, `NO_APLICA`, `CUMPLE` o `ALERTA`, los datos extraídos (valores, unidad, tipo de límite, dimensión de impacto…) y la redacción (título, enunciado, acción, solicitud al oferente) |
| Formato | JSON validado con Pydantic; cada brecha queda en `registro_brechas` |
| Parámetros | Mismo modelo y mismos topes que la verificación. En el JSON de salida, `lineamientos.huella` registra el hash de lo que recibió el modelo |

## 6. Motor de reglas (sin LLM)

| | |
|---|---|
| Módulo | `scripts/motor_riesgos.py`, orquestado por `scripts/clasificacion.py` |
| Entrada | Brecha clasificada + `criterios_empresa.json` |
| Salida | Clase (`clase`), probabilidad, impacto acotado, nivel (`nivel`), estrategia, responsable, categoría RBS, umbral, tipo de solicitud y plazo; agrupamiento de brechas en riesgos (`agrupar`), solicitudes (`solicitudes`), resumen ejecutivo (`resumen_ejecutivo`) y decisión de aceptabilidad (`decision_aceptabilidad`) |
| Parámetros | Todos en `datos/BaseConocimiento/Lineamientos/criterios_empresa.json` (umbral de brecha, probabilidad por fuente, rango de impacto por clase, matriz de nivel, consistencia, aceptabilidad, estrategia, responsables, RBS, solicitudes). El código no tiene normas, gerencias, umbrales ni matrices escritas a mano: cambiar de empresa es cambiar esa carpeta |

## 7. Informe

| | |
|---|---|
| Módulo | `scripts/main.py` (`_guardar_y_generar_dashboard`), `scripts/report_utils.py`, `scripts/comentario.py`, `scripts/dashboard_generator.py`, `scripts/costo.py` |
| Entrada | Brechas, riesgos, solicitudes y alertas del motor |
| Salida | `datos/Resultados/<oferta>/analisis_riesgos_<oferta>_<fecha_hora>[_<sufijo>].json` y `dashboard_<…>.html`. El sufijo identifica la corrida (por ejemplo `deepinfra-gpt-oss-120b-elegido` o `local-qwen3-8b-elegido`) |
| Formato | JSON con `registro_brechas` (sin agrupar: sobre él se evalúa), `riesgos` (agrupados), `solicitudes`, `alertas`, `resumen_ejecutivo`, `registro_tecnico`, `configuracion_analisis` (modelo, perfil, huellas, tokens, tiempo, costo, hardware) y `lineamientos` |
| Regla de auditabilidad | Al informe solo llegan riesgos y alertas con cita de la oferta y artículo de la KB; lo que no tenga artículo va al `registro_tecnico` |
| Comentario general | Lo redacta el modelo y el código lo valida; si no pasa la validación, se usa una plantilla. En `scripts.nube` siempre se usa la plantilla |

## 8. Evaluación

| | |
|---|---|
| Módulos | `evaluacion/evaluar.py` (una oferta), `evaluacion/tabla_comparativa.py` (configuraciones × conjuntos, gráficos a–f), `evaluacion/generalizacion.py` (gráfico G: la configuración elegida en ajuste, validación, prueba ciega y prueba externa), `evaluacion/verificar_reproduccion.py` (regenera las tablas y las compara con el histórico), `evaluacion/preparar_extras.py` y `aplicar_etiquetas.py` (precisión humana), `evaluacion/estabilidad.py`, `evaluacion/diagnostico_sin_clasificacion.py`, `evaluacion/verificar_gt_literal.py`, `evaluacion/diff_trampas.py` |
| Entrada | JSON de resultados + ground truth (`ground_truth_v3.csv`, `espejos_conformes.csv`, archivos de P5 y de P6–P12) |
| Salida | Tablas `.md`/`.csv` y gráficos `.png` en `evaluacion/resultados_*`. `evaluar.py` además escribe `<json>_extras.csv` junto al JSON |
| Métricas | Recall estricto (trampa encontrada con su frase y su artículo), falsas alarmas sobre casos conformes, IC 95 % de Wilson, precisión con el etiquetado de los extras (asistido por un LLM con criterios del autor; `docs/DATOS.md`), clase / responsable / nivel de las encontradas, estabilidad entre dos corridas |
| Etapas | **Ajuste** (P1–P2: se ajustaron prompts, recuperación y reglas), **validación** (P3–P4: se eligió la configuración y el modelo) y **prueba** (P5, prueba ciega, y P6–P12, prueba externa con ofertas generadas con ChatGPT: una sola corrida con la configuración congelada) |
| Aislamiento | `evaluacion/` nunca entra a la KB, al índice ni a un prompt |

## Reproducir una corrida

Desde la raíz del repositorio, con el entorno activado.

```powershell
# 1. Índice de la KB (una vez)
python -m scripts.vector_db_manager --indexar

# 2. Recuperación con el perfil elegido (sin LLM)
python -m scripts.recuperar datos\ProyectoAnalizar\P6_oferta_BPD.pdf --perfil-recuperacion elegido

# 3a. Verificación y clasificación en la nube (requiere DEEPINFRA_API_KEY en .env); --estimar muestra pares y costo sin llamar a la API
python -m scripts.nube --reusar-recuperacion <json_de_recuperacion> --pdf datos\ProyectoAnalizar\P6_oferta_BPD.pdf --modelo openai/gpt-oss-120b --estimar
python -m scripts.nube --reusar-recuperacion <json_de_recuperacion> --pdf datos\ProyectoAnalizar\P6_oferta_BPD.pdf --modelo openai/gpt-oss-120b

# 3b. O en local con qwen3:8b sobre los mismos pares (requiere Ollama)
python -m scripts.run_oferta datos\ProyectoAnalizar\P6_oferta_BPD.pdf --reusar-recuperacion <json_de_recuperacion>
```

Para P1–P4, `scripts\correr_reeval_nube.ps1` encadena los pasos 2 y 3a (y lo mismo hace `scripts\correr_reeval_local.ps1` para el 3b).

**Prueba mínima en la nube** (unos centavos): `--max-pares N` verifica solo los primeros N pares, en el orden de las secciones, y agrega `-humoN` al nombre de salida (así ninguna config de `evaluacion/` lo toma); `--salida-dir` la manda fuera de `datos/Resultados`. Con la recuperación oficial de P1, que ya está en el repositorio:

```powershell
python -m scripts.nube --reusar-recuperacion datos\Resultados\P1_oferta_TBP01\recuperacion_elegido_P1_oferta_TBP01_20261114_132924.json --pdf datos\ProyectoAnalizar\P1_oferta_TBP01.pdf --proveedor deepinfra --modelo openai/gpt-oss-120b --max-pares 40 --salida-dir prueba_minima
```

`scripts.nube` no calcula embeddings: busca el texto de cada artículo en el índice por metadatos, así que el índice tiene que estar construido (paso 1).

## Reproducir una evaluación

```powershell
# Una oferta
python -m evaluacion.evaluar --resultado <json> --oferta P6

# Tabla y gráficos de un conjunto de configuraciones (no llama a ninguna API)
python -m evaluacion.tabla_comparativa --config evaluacion\config_p6p12.json
python -m evaluacion.tabla_comparativa --config evaluacion\config_reeval.json

python -m evaluacion.tabla_comparativa --config evaluacion\config_p5.json

# Generalización de la configuración elegida en ajuste (P1–P2), validación (P3–P4), prueba ciega (P5) y prueba externa (P6–P12)
python -m evaluacion.generalizacion

# Reproducción de las cifras: regenera todas las tablas y las compara con las del histórico (escribe docs\VERIFICACION.md)
python -m evaluacion.verificar_reproduccion

# Precisión: preparar los extras para etiquetar y volcar las etiquetas
python -m evaluacion.preparar_extras --config "gpt-oss-120b esfuerzo bajo (elegida)" --ofertas P6 P7 P8 P9 P10 P11 P12 --archivo-config evaluacion\config_p6p12.json
python -m evaluacion.aplicar_etiquetas --etiquetas <csv_unificado>

# Estabilidad entre dos corridas iguales
python -m evaluacion.estabilidad --a <json_A> --b <json_B> --oferta P3
```

## Hardware

- La recuperación (BGE-M3 y bge-reranker-v2-m3) corre en CPU.
- La verificación local con `qwen3:8b` usa Ollama (GPU recomendada; el servidor se arranca con `OLLAMA_KV_CACHE_TYPE=q8_0` y `OLLAMA_FLASH_ATTENTION=1`, según `config.py`). La verificación en la nube no usa GPU local.
- Cada JSON de resultados registra el hardware y los tiempos de su corrida en `configuracion_analisis` (`scripts/costo.py`).
- Especificación del equipo usado en la tesis (CPU, GPU, RAM): a completar por el autor.
