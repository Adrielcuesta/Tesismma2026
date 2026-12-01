# Inventario del repositorio (reorganización de cierre)

Estado de partida: tag `v1-historico-completo` (commit `2185aed`, rama `kb-ferroviaria`), que conserva todo tal como estaba. La rama `limpieza-main` sale de ese tag.
Incluye los 208 archivos versionados fuera de `datos/` en el tag; `datos/` (366 archivos en el tag) se lista por carpeta y por tipo.

**Cómo se decidió quién usa cada archivo.** Se buscaron, sin mirar a ojo:
1. imports absolutos y relativos (`from scripts…`, `from evaluacion…`, `from . import…`, incluidos los tardíos dentro de funciones);
2. invocaciones `-m scripts.X` / `-m evaluacion.X` en los `.ps1`, `.md`, `.py`, el `Dockerfile` y el README;
3. el nombre de cada archivo en todos los archivos de texto versionados.

Un archivo va a «sacar» solo si ninguna de las tres búsquedas lo encuentra fuera de sí mismo. Ante la duda, va a `experimentos/`.
Los registros de corridas de `datos/Resultados/*.txt` no se abrieron (está prohibido leer `datos/`): los comandos viejos que aparezcan ahí tienen su equivalencia en `experimentos/README.md`.

Columnas: **Usa** = pipeline · evaluación · tests · MVP · comando documentado · nadie. **Destino** = pipeline · evaluación · experimentos · tests · docs · raíz (despliegue y configuración) · sacar.

## Raíz y configuración

| Ruta | Para qué sirve | Usa | Destino | Ruta nueva |
|---|---|---|---|---|
| `app.py` | MVP web (Flask). Ahora también modo demo. | MVP, tests (`test_app.py`), Dockerfile | raíz | = |
| `requirements.txt` | Dependencias fijadas, transitivas incluidas (versiones del venv de trabajo) | Dockerfile, instalación | raíz | = |
| `requirements-experimentos.txt` (nuevo) | Ragas y `datasets` con sus dependencias propias (pyarrow, entre otras) | `experimentos/evaluate_rag.py` | raíz | — |
| `Dockerfile` | Imagen del MVP (gunicorn) | despliegue | raíz | = |
| `.dockerignore` | Exclusiones de la imagen | Docker | raíz | = |
| `.env.example` | Plantilla de variables (sin claves) | instalación | raíz | = |
| `.gitignore` | Exclusiones de git | git | raíz | = (se ignora `.claude/` completa) |
| `README.md` | Presentación del proyecto | comando documentado | docs | = (reescrito) |
| `.claude/settings.json` | Configuración local del editor (reglas de lectura) | nadie (herramienta local) | sacar del versionado | `git rm --cached`: queda en disco, ignorado |
| `.claude/progreso_b4.md` | Notas de avance de la etapa B4 | nadie | sacar del versionado | `git rm --cached`: queda en disco, ignorado |

## `scripts/` (pipeline)

| Ruta | Para qué sirve | Usa | Destino | Ruta nueva |
|---|---|---|---|---|
| `scripts/__init__.py` | Paquete `scripts` | pipeline | pipeline | = |
| `scripts/config.py` | Parámetros, rutas, perfiles de recuperación, modelos | pipeline, MVP, tests | pipeline | = (solo se actualizaron comentarios con la ruta nueva del diagnóstico) |
| `scripts/main.py` | Orquestador: `run_analysis`, verificación por sección, guardado | pipeline, MVP, tests | pipeline | = |
| `scripts/nube.py` | Verificación y clasificación con un modelo en la nube sobre la recuperación guardada (corridas de gpt-oss-120b) | pipeline (`rag_components` importa `ClienteNube`), `.ps1`, tests | pipeline | = |
| `scripts/run_oferta.py` | Corrida local de una oferta desde consola | `.ps1`, tests | pipeline | = |
| `scripts/recuperar.py` | Solo recuperación (sin LLM) con un perfil; JSON para `scripts.nube` | pipeline, MVP (`aplicar_perfil`), `.ps1`, tests | pipeline | = |
| `scripts/document_utils.py` | Extracción de texto, chunker por artículo, secciones, oraciones | pipeline, tests | pipeline | = |
| `scripts/vector_db_manager.py` | Índice ChromaDB de la KB (`--indexar`, `--resumen`) | pipeline, tests | pipeline | = |
| `scripts/embeddings.py` | Backends de embeddings (bge-m3 y alternativos) | pipeline (`vector_db_manager`), tests | pipeline | = |
| `scripts/rag_components.py` | Prompts, cadenas LLM, recuperación por sección, validación | pipeline, tests | pipeline | = (solo un comentario) |
| `scripts/schemas.py` | Esquemas Pydantic | pipeline, tests | pipeline | = |
| `scripts/lineamientos.py` | Carga de NORM_06/NORM_07 según `criterios_empresa.json` | pipeline, tests | pipeline | = |
| `scripts/clasificacion.py` | Validación de la clasificación del LLM 2 | pipeline, tests | pipeline | = |
| `scripts/motor_riesgos.py` | Motor de reglas NORM_07 (clase, nivel, responsable, solicitudes…) | pipeline, tests | pipeline | = |
| `scripts/comentario.py` | Comentario general (LLM validado o plantilla) | pipeline, tests | pipeline | = |
| `scripts/costo.py` | Tiempo, tokens y hardware de la corrida | pipeline, tests | pipeline | = |
| `scripts/report_utils.py` | Guardado del informe | pipeline | pipeline | = |
| `scripts/dashboard_generator.py` | Dashboard HTML | pipeline, MVP, tests | pipeline | = |
| `scripts/huella_recuperacion.py` | Huella de los pares verificados | pipeline, evaluación, tests | pipeline | = |
| `scripts/descargar_modelo.py` | Descarga de BGE-M3 a `modelos_locales/` | MVP | pipeline | = |
| `scripts/correr_final_local.ps1` | Corrida final local de v1 (qwen3:8b) | comando documentado, `datos/Resultados/final_local_*.txt` | pipeline (corridas) | = |
| `scripts/correr_final_nube.ps1` | Corrida final en la nube de v1 (Qwen3-32B) | comando documentado | pipeline (corridas) | = |
| `scripts/correr_reeval_nube.ps1` | Recuperación con el perfil elegido + corridas en la nube (Qwen3-32B, gpt-oss-120b) de P1–P4 | comando documentado, tests | pipeline (corridas) | = |
| `scripts/correr_reeval_local.ps1` | qwen3:8b local con los mismos pares de la recuperación elegida | comando documentado, tests | pipeline (corridas) | = |
| `scripts/cerrar_evaluacion.ps1` | Evalúa todas las configuraciones de un config y arma la tabla | comando documentado, tests | evaluación | `evaluacion/cerrar_evaluacion.ps1` (invoca `experimentos.juez` con `-ConJuez`) |
| `scripts/elegir_json.py` | Elige el JSON más reciente por condición (resuelve los `auto`) | evaluación (`tabla_comparativa`), tests, `relanzar_con_rag_p3p4.ps1` | evaluación | `evaluacion/elegir_json.py` |
| `scripts/curva_recuperacion.py` | Curva de recuperación por embedding | experimento (`diagnostico_recuperacion curva`), tests | experimentos | `experimentos/curva_recuperacion.py` |
| `scripts/diagnostico_recuperacion.py` | Diagnósticos híbrida / recorte / curva | comando documentado, tests | experimentos | `experimentos/diagnostico_recuperacion.py` (salida por defecto: `experimentos/resultados/`) |
| `scripts/evaluate_rag.py` | Evaluación Ragas de la primera versión | README anterior | experimentos | `experimentos/evaluate_rag.py` |
| `scripts/reclasificar.py` | Reaplica el motor a un JSON guardado | tests, `v2_fase0.md` | experimentos | `experimentos/reclasificar.py` |
| `scripts/correr_prueba_B5.ps1` | Prueba B5 nocturna | tests, registro `prueba_B5_*.txt` | experimentos | `experimentos/correr_prueba_B5.ps1` |
| `scripts/relanzar_con_rag_p3p4.ps1` | Relanzamiento de P3–P4 con RAG (v1) | tests, registro `relanzar_con_rag_*.txt` | experimentos | `experimentos/relanzar_con_rag_p3p4.ps1` |

## `evaluacion/`

| Ruta | Para qué sirve | Usa | Destino | Ruta nueva |
|---|---|---|---|---|
| `evaluacion/evaluar.py` | Evaluación determinista contra el ground truth | evaluación, tests | evaluación | = |
| `evaluacion/externas.py` | Lectura del ground truth de P6–P12 | evaluación, tests | evaluación | = |
| `evaluacion/p5.py` | Lectura del ground truth y controles de P5 | evaluación, tests | evaluación | = |
| `evaluacion/tabla_comparativa.py` | Tabla y gráficos por configuración | evaluación, `.ps1`, tests | evaluación | = (import de `elegir_json`) |
| `evaluacion/preparar_extras.py` | CSV de extras para etiquetar | evaluación, tests | evaluación | = |
| `evaluacion/aplicar_etiquetas.py` | Vuelca las etiquetas de los extras a cada `<json>_extras.csv` | evaluación, tests | evaluación | = |
| `evaluacion/estabilidad.py` | Acuerdo entre dos corridas iguales | evaluación, tests | evaluación | = |
| `evaluacion/diagnostico_sin_clasificacion.py` | Pares Incumple/Revisar que terminan sin brecha (P6–P12) | evaluación, tests | evaluación | = |
| `evaluacion/verificar_gt_literal.py` | ¿Cada trampa aparece literal en la oferta? | evaluación, tests | evaluación | = |
| `evaluacion/diff_trampas.py` | Diferencia trampa por trampa entre dos corridas | evaluación, tests | evaluación | = |
| `evaluacion/oferta_texto.py` | Texto y oraciones de las ofertas para los diagnósticos | `diff_trampas`, `verificar_gt_literal` | evaluación | = |
| `evaluacion/build_gt_v3.py` | Construye `ground_truth_v3.csv` | tests (`test_ground_truth_v3.py`) | evaluación | = |
| `evaluacion/juez.py` | Juez LLM externo (descartado) | `cerrar_evaluacion.ps1 -ConJuez`, `muestra_validacion`, tests | experimentos | `experimentos/juez.py` |
| `evaluacion/muestra_validacion.py` | Muestra para validar al juez | tests | experimentos | `experimentos/muestra_validacion.py` |
| `evaluacion/figura_curva_final.py` | Figura final de la curva | comando documentado, tests | experimentos | `experimentos/figura_curva_final.py` |
| `evaluacion/figura_embeddings.py` | Figura comparativa de embeddings | tests | experimentos | `experimentos/figura_embeddings.py` |
| `evaluacion/v2_listar_no_verificables.py` | Propuesta A de la v2 (no adoptada) | `v2_medir_ab`, tests | experimentos | `experimentos/v2_listar_no_verificables.py` |
| `evaluacion/v2_medir_ab.py` | Medición de la v2 (no adoptada) | tests | experimentos | `experimentos/v2_medir_ab.py` |
| `evaluacion/config_final.json` | Config de la tabla de v1 | evaluación | evaluación | = |
| `evaluacion/config_reeval.json` | Config de la reevaluación (incluye gpt-oss-120b P1–P4) | evaluación, `generalizacion` | evaluación | = |
| `evaluacion/config_p6p12.json` | Config de la prueba externa P6–P12 | evaluación, `generalizacion` | evaluación | = |
| `evaluacion/config_p5.json` | Config de P5 (prueba ciega) | evaluación, `generalizacion` | evaluación | = (se agregó `"salida": "evaluacion/resultados_p5"`: sin ella escribía encima de `resultados_finales/`) |
| `evaluacion/config_tabla_ejemplo.json` | Plantilla de config (con campos COMPLETAR) | comando documentado (docstrings) | evaluación | = |
| `evaluacion/ground_truth_v3.csv` | Trampas P1–P4 (60) | evaluación, tests | evaluación | = |
| `evaluacion/espejos_conformes.csv` | Casos conformes P1–P4 | evaluación | evaluación | = |
| `evaluacion/ground_truth_P5.json`, `controles_negativos_P5.json`, `mapa_trampas_P5.csv` | Ground truth, controles y mapa de P5 | evaluación (`p5.py`), tests | evaluación | = |
| `evaluacion/P6_trampas_v2.csv` … `P12_trampas_v2.csv` (7) y `P6_conformes_v2.csv` … `P12_conformes_v2.csv` (7) | Ground truth de P6–P12 | evaluación (`externas.py`), tests | evaluación | = |
| `evaluacion/resultados_finales/` (6 archivos: `tabla_comparativa.md/.csv`, `comparacion_sin_rag.md`, `grafico_a/b/c`) | Resultados de v1 | docs / tesis | evaluación | = |
| `evaluacion/resultados_reeval/` (13 archivos: tabla `.md`/`.csv`, comparación sin RAG, 3 `diff_trampas_*.md`, gráficos a, b (v1 y reevaluación), c, d, e y f) | Resultados de la reevaluación con la recuperación elegida | docs / tesis, `figura_curva_final` | evaluación | = |
| `evaluacion/resultados_p6p12/` (tabla `.md`/`.csv`, `detalle_trampas.csv`, gráficos a, b, d, f y g, `generalizacion.md`) | Resultados de la prueba externa y de la generalización | docs / tesis | evaluación | = (`generalizacion.md` y `grafico_g` se regeneraron con cuatro grupos; el resto, regenerado, quedó idéntico byte a byte) |
| `evaluacion/resultados_p6p12/grafico_c_recall_costo_tiempo.png` | Gráfico C de una corrida anterior: con una sola configuración ya no se genera | nadie | sacar | `git rm` |
| `evaluacion/resultados_p5/` (nuevo) | Tabla y gráficos de P5 | docs / tesis | evaluación | generado con `config_p5.json` |
| `evaluacion/verificar_reproduccion.py` (nuevo) | Regenera las tablas y las compara con las del histórico | comando documentado, `docs/VERIFICACION.md` | evaluación | — |
| `evaluacion/diagnosticos/.gitkeep` | Mantiene la carpeta | — | evaluación | = |
| `evaluacion/diagnosticos/extras_pendientes_gptoss_P1P2.csv`, `…_P3P4.csv`, `…gpt-oss-120b-esfuerzo-bajo-elegida_P6P7P8P9P10P11P12.csv` | Etiquetas de los extras (precisión; etiquetado asistido por un LLM, ver `docs/DATOS.md`) | evaluación (`aplicar_etiquetas`) | evaluación | = |
| `evaluacion/diagnosticos/pares_sin_clasificacion.md` | Diagnóstico vigente del clasificador | evaluación | evaluación | = |
| `evaluacion/diagnosticos/p6p12/pares_sin_clasificacion.csv`, `pares_sin_clasificacion_resumen.md`, `verificar_gt_literal.md/.csv` | Diagnósticos vigentes de P6–P12 (`diagnostico_sin_clasificacion`, `verificar_gt_literal`) | evaluación | evaluación | = |
| `evaluacion/diagnosticos/p6p12/desacuerdos.csv`, `detalle_trampas.csv` | Salidas del primer diagnóstico de P6–P12 (scripts temporales) | nadie (citados en `pares_sin_clasificacion.md`) | experimentos | `experimentos/resultados/p6p12/` |
| `evaluacion/diagnosticos/estabilidad_P3_gpt-oss-120b.md`, `estabilidad_P4_gpt-oss-120b.md` | Estabilidad entre dos corridas iguales | tesis | evaluación | = |
| `evaluacion/diagnosticos/extras_pendientes_gptoss_P5.csv` | Etiquetas de los extras de P5 (41 de 41 etiquetadas) | evaluación (`aplicar_etiquetas`) | evaluación | = |
| `evaluacion/diagnosticos/extras_pendientes_gpt-oss-120b-esfuerzo-bajo-elegida_P5.csv` | Borrador de la anterior, sin etiquetas (0 de 41) | nadie | sacar | `git rm` |
| `evaluacion/diagnosticos/verificar_gt_literal.md/.csv` | Verificación literal del ground truth P1–P4 | evaluación | evaluación | = |
| `evaluacion/diagnosticos/curva_recuperacion_2026-11-14.md/.csv`, `curva_recall_2026-11-14.png`, `curva_recall_vs_pares_2026-11-14.png`, `curva_costo_2026-11-14.png` | Resultado de la curva de recuperación | `figura_curva_final` (datos por defecto) | experimentos | `experimentos/resultados/` |
| `evaluacion/diagnosticos/figura_curva_final.md/.png`, `figura_curva_final_gemini.md/.png`, `figura_embeddings.png` | Figuras de la curva y de embeddings | tesis | experimentos | `experimentos/resultados/` |
| `evaluacion/diagnosticos/diagnostico_hibrida_2026-11-08.csv`, `diagnostico_recorte_2026-11-08_{cupos,oraciones.csv,union}.csv` | Diagnósticos híbrida y recorte (base de los perfiles) | comentarios de `config.py` | experimentos | `experimentos/resultados/` |
| `evaluacion/diagnosticos/v2_fase0.md`, `v2_medicion_AB_P1P2.md`, `v2_no_verificables.md` | Resultados de la v2 (no adoptada) | tesis | experimentos | `experimentos/resultados/` |
| `evaluacion/diagnosticos/backup_1714/` (4 archivos) | Copia previa de la curva | nadie | experimentos (histórico) | `experimentos/historico/backup_1714/` |
| `evaluacion/diagnosticos/curva_log.txt`, `curva_log_3modelos.txt` | Registros de consola de la curva | nadie | experimentos (histórico) | `experimentos/historico/` |
| `evaluacion/Historico/build_gt.py`, `ground_truth_ofertas_v1.json/.jsonl`, `mapa_trampas_en_ofertas.csv`, `matriz_trampas_v1.csv` | Ground truth v1 (reemplazado por v3) | nadie fuera de la carpeta | experimentos (histórico) | `experimentos/historico/ground_truth_v1/` |

## `docs/` y `static/`

| Ruta | Para qué sirve | Usa | Destino | Ruta nueva |
|---|---|---|---|---|
| `docs/prompts/prompt_B4_clasificacion_NORM07.md` | Texto del prompt de clasificación (el test exige que coincida con el del código) | tests (`test_clasificacion.py`) | docs | = |
| `docs/prompts/prompt_B5_clasificacion_verificable.md` | Especificación del cambio B5 | nadie | experimentos (histórico) | `experimentos/historico/prompt_B5_clasificacion_verificable.md` |
| `docs/logo_itba_rag.png` | Copia idéntica (byte a byte) de `static/images/logo_itba_rag.png` | nadie (el README usa la de `static/`) | sacar | `git rm` |
| `static/images/logo_itba_rag.png` | Logo del README | README | docs | = |
| `static/images/header_banner_abstract.png`, `itba.png`, `logo-itba.png` | Imágenes del MVP y del dashboard | MVP, pipeline (`dashboard_generator`) | raíz | = |

## `tests/`

Todos quedan en `tests/`. Los que cubren módulos movidos cambian solo el import o la ruta.

| Ruta | Qué cubre | Cambio |
|---|---|---|
| `tests/test_app.py` | MVP | + 4 tests del modo demo |
| `tests/test_compilacion.py` | Compila todo el código sin advertencias | ahora incluye `experimentos/` y `app.py` |
| `tests/test_curva_recuperacion.py`, `test_diagnostico_recuperacion.py` | Curva y diagnóstico | import desde `experimentos`; salida por defecto `experimentos/resultados/` |
| `tests/test_figura_curva_final.py`, `test_figura_embeddings.py` | Figuras de la curva | import desde `experimentos` |
| `tests/test_juez_y_tabla.py` | Juez, muestra y tabla | import de `juez` y `muestra_validacion` desde `experimentos`; ruta del `.ps1` en `evaluacion/` |
| `tests/test_reclasificar.py`, `test_v2_fase0.py`, `test_script_prueba_b5.py`, `test_relanzar_con_rag.py` | Experimentos | import / ruta en `experimentos/` |
| `tests/test_recuperacion_elegida.py` | Perfil elegido, recuperación reusada, `.ps1` de reevaluación | `elegir_json` desde `evaluacion` |
| `tests/test_analisis_punta_a_punta.py`, `test_clasificacion.py`, `test_comentario.py`, `test_costo.py`, `test_dashboard.py`, `test_diff_trampas.py`, `test_embeddings.py`, `test_estabilidad.py`, `test_evaluar.py`, `test_externas.py`, `test_ground_truth_v3.py`, `test_lineamientos.py`, `test_motor_riesgos.py`, `test_nube.py`, `test_nube_reintento.py`, `test_oraciones.py`, `test_p5.py`, `test_preparar_extras.py`, `test_recuperacion.py`, `test_reeval_tabla.py`, `test_robustez_llm.py`, `test_run_oferta.py`, `test_secciones.py`, `test_validacion.py`, `test_verificacion.py`, `test_verificar_gt_literal.py` | Pipeline y evaluación | sin cambios |
| `tests/fixtures/` (6 archivos: `criterios_empresa.json`, `resultado_ejemplo.json`, `estabilidad_a.json`, `estabilidad_b.json`, `estabilidad_b_otra_huella.json`, `estabilidad_gt.csv`) | Datos de prueba | sin cambios |

## `datos/` (por carpeta y tipo; no se abrió ningún documento)

| Carpeta | En el tag | En `main` | Destino |
|---|---|---|---|
| `datos/BaseConocimiento/Normativa` | 5 (NORM_01 a NORM_05) | 5 | = (KB indexada) |
| `datos/BaseConocimiento/Lineamientos` | 3 (NORM_06, NORM_07, `criterios_empresa.json`) | 3 | = (no se indexa) |
| `datos/ProyectoAnalizar` | 17 (P1–P12; P5–P9 en `.pdf` y `.docx`) | 17 | = |
| `datos/Resultados` | 339 | 103 | Solo las corridas oficiales (ver abajo); el resto queda en el histórico |
| `datos/tmp_desacuerdos.py`, `datos/tmp_detalle.py` | 2 | 0 | experimentos: `experimentos/historico/p6p12/` (citados por nombre en `pares_sin_clasificacion.md`) |

**Qué queda en `datos/Resultados`** (lista armada por código a partir de las configs, sin abrir los JSON): los 40 JSON que nombran o resuelven
`config_final.json`, `config_reeval.json`, `config_p5.json` y `config_p6p12.json` (con los 4 sin RAG); sus `_extras.csv`, `_juez.csv` y
`_juez_espejos.csv`; los 12 `recuperacion_elegido_*.json` cuyos sha256 guardan esos JSON (`tabla_comparativa` los lee para la columna de recuperación);
`recuperacion_elegido.json` (lo usan `scripts/correr_reeval_*.ps1`) y los 2 JSON de `estabilidad/`.

**Qué se saca (236 archivos, `git rm`)**: 21 JSON de análisis que no figuran en ninguna config (corridas descartadas, parciales y pruebas de humo `-humoN`), 6 JSON de recuperación que no usa ninguna corrida oficial (entre ellos los `local` y `amplio` de P3–P4), 63 dashboards `.html`, 98 `evaluacion_*.md/.csv` sueltos de `evaluar.py`, 23 `log_analisis_*.txt`, 17 registros de consola `.txt`, 4 `sinrag_coincidencias.csv`, 3 CSV de extras de corridas no oficiales o de formato anterior (`extras_revision*.csv`) y un `.csv.bak`. Nada de esto lo lee el código de evaluación: las tablas regeneradas antes y después
de sacarlos son idénticas byte a byte. Los dos `.zip` de `Resultados/` nunca estuvieron versionados; ahora `.gitignore` los excluye.

## Archivos nuevos de esta reorganización

| Ruta | Para qué sirve |
|---|---|
| `evaluacion/generalizacion.py`, `tests/test_generalizacion.py` | Gráfico G y tabla de generalización (ajuste, validación, prueba ciega y prueba externa) |
| `evaluacion/verificar_reproduccion.py`, `docs/VERIFICACION.md` | Reproducción de las cifras frente al histórico |
| `tests/test_punta_a_punta.py`, `tests/fixtures/punta_a_punta/` (oferta y norma de prueba, en texto) | Pipeline completo sin modelos; variante opcional con el índice real |
| `evaluacion/resultados_p5/` | Tabla y gráficos de P5 |
| `experimentos/__init__.py`, `experimentos/README.md`, `experimentos/resultados/.gitkeep` | Paquete y guía de los experimentos |
| `docs/INVENTARIO.md`, `docs/PIPELINE.md`, `docs/DATOS.md` | Documentación |

Cambios en archivos existentes (sin tocar el comportamiento del pipeline): imports y rutas de los módulos movidos; `tabla_comparativa.grafico_errores_por_criticidad`
ya no falla cuando ninguna trampa tiene sufijo de sutileza -A/-M/-B (caso P5); `app.py`, modo demo y orden de la lista (primero la corrida del modelo del MVP);
`requirements.txt` (se agregan `pytest`, `openai`, `httpx`, `huggingface-hub`, `langchain-text-splitters` y `Werkzeug`, que el código importa directamente, se fija
`matplotlib` y se saca `langchain-huggingface`, que nadie importa ni requiere); `.env.example` (`MVP_DEMO`); `.gitignore`.

## Sin versionar que no deben entrar al commit

`REVISION_NOCTURNA.md` (notas de trabajo de una etapa anterior), `x.png` (imagen suelta en la raíz, sin referencias), `datos/Resultados/*.zip`,
los índices de ChromaDB, `modelos_locales/`, `.cache/`, `venv/`, `.env` y `prueba_minima/` (salida de la prueba mínima en la nube).
