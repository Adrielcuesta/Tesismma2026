# Experimentos

Lo que se usó para tomar decisiones de diseño pero **no forma parte del pipeline** (`scripts/`) ni de la evaluación vigente (`evaluacion/`).
Nada de esta carpeta se importa desde el pipeline. Los módulos se corren desde la raíz del repositorio con `python -m experimentos.<módulo>`.

La columna «Sección de la tesis» indica dónde se informa cada experimento en el documento de la tesis.

## Scripts

| Script | Experimento | Sección de la tesis |
|---|---|---|
| `diagnostico_recuperacion.py` | Diagnóstico de la recuperación sin LLM: `hibrida` (densa contra BM25 + densa con RRF), `recorte` (unión densa + reranker, consultas por oración con cifras) y `curva` (delega en `curva_recuperacion.py`). De acá salen los perfiles `amplio` y `elegido` de `scripts/config.py`. | 5.1 (recuperación) |
| `curva_recuperacion.py` | Curva de recuperación sobre P1–P2: recall de trampas y de casos conformes frente a K y a los pares verificados, por embedding (bge-m3, qwen3-local, deepinfra, gemini). | 5.1 (recuperación) |
| `figura_curva_final.py` | Figura final de la curva (BGE-M3 solo denso) con costo en USD y horas, ajuste y banda de Wilson. Lee `resultados/curva_recuperacion_2026-11-14.csv` y `evaluacion/resultados_reeval/tabla_comparativa.csv`. | 5.1 (recuperación) |
| `figura_embeddings.py` | Comparación de embeddings (recall frente a pares, AUC en escala log) a partir del CSV de la curva. | 5.1 (recuperación) |
| `juez.py` | Juez LLM externo de precisión (DeepSeek-V3.2). Descartado: en el control con casos conformes tuvo especificidad del 41 % (comentario de `evaluacion/cerrar_evaluacion.ps1`); la precisión se mide con el etiquetado de los extras (`docs/DATOS.md`). Se activa con `cerrar_evaluacion.ps1 -ConJuez`. | 5.4 (precisión, control del juez) |
| `muestra_validacion.py` | Muestra estratificada de brechas para validar a mano el veredicto del juez. | 5.4 (precisión, control del juez) |
| `v2_listar_no_verificables.py` | Propuesta A de la v2 (no adoptada): excluir artículos de alcance, objeto o prevalencia por título. | 5.4 (propuesta v2, no adoptada) |
| `v2_medir_ab.py` | Medición de las propuestas A y B de la v2 como posproceso sobre P1–P2. Resultado en `resultados/v2_*.md`. | 5.4 (propuesta v2, no adoptada) |
| `reclasificar.py` | Vuelve a aplicar el motor de reglas a un JSON guardado, sin LLM (se usó con los JSON de P1–P2 de la prueba B5). | 5.4 (propuesta v2, no adoptada) |
| `evaluate_rag.py` | Evaluación con Ragas de la primera versión del sistema (antes de la KB ferroviaria). Histórico. | 4.8 (historia de iteraciones: primera versión evaluada con Ragas) |
| `correr_prueba_B5.ps1` | Corrida nocturna de la prueba B5 (P1 y P2 con RAG en modo verificación). | 4.8 |
| `relanzar_con_rag_p3p4.ps1` | Relanzamiento de las corridas con RAG de P3–P4 que fallaron en la corrida final local de v1. | 5.3 (RAG frente a sin RAG) |

## Carpetas

- `resultados/`: salidas de los experimentos (curva de recuperación, figuras de la curva y de embeddings, diagnósticos híbrida/recorte del 2026-11-08, medición de la v2). Es también la carpeta de salida por defecto de `diagnostico_recuperacion.py`.
  `resultados/p6p12/`: `desacuerdos.csv` y `detalle_trampas.csv` del primer diagnóstico de P6–P12, generados por los scripts de `historico/p6p12/` (el diagnóstico vigente es `evaluacion/diagnostico_sin_clasificacion.py`).
- `historico/`: material superado que se conserva como respaldo:
  - `ground_truth_v1/`: ground truth v1 (reemplazado por `evaluacion/ground_truth_v3.csv`) y el script que lo armaba;
  - `backup_1714/`: copia de la curva del 2026-11-14 previa a la versión final;
  - `curva_log*.txt`: registros de consola de las corridas de la curva;
  - `prompt_B5_clasificacion_verificable.md`: especificación del cambio B5 (condiciones de clase verificables por código).
  - `p6p12/tmp_desacuerdos.py`, `p6p12/tmp_detalle.py`: scripts temporales del primer diagnóstico de P6–P12 (estaban en `datos/`). `pares_sin_clasificacion.md` y `diagnostico_sin_clasificacion.py` comparan sus claves con las de `tmp_desacuerdos.py`.

## Comandos anteriores a la reorganización

Los registros de corridas (`datos/Resultados/*.txt`) y los `.md` históricos citan las rutas viejas. Equivalencias:

| Comando en los registros | Comando actual |
|---|---|
| `python -m scripts.diagnostico_recuperacion …` | `python -m experimentos.diagnostico_recuperacion …` |
| `python -m scripts.reclasificar …` | `python -m experimentos.reclasificar …` |
| `python -m scripts.evaluate_rag` | `python -m experimentos.evaluate_rag` |
| `python -m scripts.elegir_json …` | `python -m evaluacion.elegir_json …` |
| `python -m evaluacion.juez …` | `python -m experimentos.juez …` |
| `python -m evaluacion.muestra_validacion …` | `python -m experimentos.muestra_validacion …` |
| `python -m evaluacion.figura_curva_final …` | `python -m experimentos.figura_curva_final …` |
| `python -m evaluacion.figura_embeddings …` | `python -m experimentos.figura_embeddings …` |
| `python -m evaluacion.v2_listar_no_verificables …` / `v2_medir_ab …` | `python -m experimentos.v2_listar_no_verificables …` / `v2_medir_ab …` |
| `.\scripts\cerrar_evaluacion.ps1` | `.\evaluacion\cerrar_evaluacion.ps1` |
| `.\scripts\correr_prueba_B5.ps1`, `.\scripts\relanzar_con_rag_p3p4.ps1` | `.\experimentos\correr_prueba_B5.ps1`, `.\experimentos\relanzar_con_rag_p3p4.ps1` |

Los comandos del pipeline (`scripts.nube`, `scripts.run_oferta`, `scripts.recuperar`, `scripts.vector_db_manager`) y los `.ps1` de las corridas (`scripts/correr_final_*.ps1`, `scripts/correr_reeval_*.ps1`) no cambiaron.
