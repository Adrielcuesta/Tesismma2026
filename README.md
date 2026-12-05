<p align="center">
  <img src="static/images/logo_itba_rag.png" alt="Logo Proyecto RAG ITBA" width="250"/>
</p>
<h1 align="center">Análisis de riesgos de ofertas técnicas ferroviarias con RAG</h1>
<p align="center">
  <strong>ITBA - Instituto Tecnológico Buenos Aires</strong><br>
  <strong>Maestría en Management & Analytics</strong><br>
  <strong>Alumno: Adriel J. Cuesta</strong>
</p>

Repositorio: [https://github.com/Adrielcuesta/tesismma2026](https://github.com/Adrielcuesta/tesismma2026)

## Qué problema resuelve

En una licitación de maquinaria para talleres ferroviarios, cada oferta técnica tiene que revisarse contra cientos de artículos de normativa interna, y un incumplimiento puede esconderse en una sola cifra: un curado de 14 días donde la norma exige 28. Esa revisión la hacen pocos especialistas, con muchas ofertas a la vez, y los asistentes de IA de uso general no sirven para esto porque no conocen la normativa de la empresa ni permiten auditar sus conclusiones. Este sistema hace una primera revisión auditable: contrasta cada sección de la oferta solo con los artículos que le aplican y entrega una lista de riesgos priorizada, en la que cada riesgo trae la cita textual de la oferta y el artículo que lo respalda, con la clase, el nivel, el responsable y la solicitud al oferente calculados por reglas fijas según los criterios de la propia empresa. No reemplaza al evaluador: le indica dónde mirar con lupa.

## Qué es esta rama

`kb-ferroviaria` es el **histórico completo** del desarrollo de la tesis: todas las corridas (también las descartadas y las pruebas de humo), sus dashboards, los registros de consola, las evaluaciones sueltas y los diagnósticos intermedios.

- El tag `v1-historico-completo` conserva el estado exacto de las corridas. Esta rama solo le agrega encima este README, el índice de corridas y los requirements reproducibles.
- La versión limpia, con el pipeline, la evaluación y los experimentos separados, la documentación completa (`docs/PIPELINE.md`, `docs/DATOS.md`) y la verificación de que las tablas se reproducen (`python -m evaluacion.verificar_reproduccion`), está en `main`. Para usar o revisar el sistema, conviene empezar por `main`.

Qué corrida usa cada tabla y cuáles se descartaron: [docs/INDICE_CORRIDAS.md](docs/INDICE_CORRIDAS.md).

## Instalación

Requisitos: Python 3.12 y Git.

```powershell
git clone https://github.com/Adrielcuesta/tesismma2026.git
cd tesismma2026
git checkout kb-ferroviaria
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1          # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
```

- `requirements.txt` tiene las mismas versiones que el de `main` (todas fijas, incluidas las transitivas). Se verificó con una instalación limpia en esta rama: `pip check` sin conflictos y la suite de tests completa.
- Los scripts de Ragas (`scripts/evaluate_rag.py`, primera versión del sistema) necesitan además `pip install -r requirements-experimentos.txt`.
- El tag `v1-historico-completo` conserva el `requirements.txt` de entonces.

Los scripts se corren como módulos desde la raíz (`python -m scripts.nube …`, `python -m evaluacion.evaluar …`). En esta rama, los que en `main` están en `experimentos/` (curva y diagnóstico de la recuperación, Ragas, reclasificación, `correr_prueba_B5.ps1`, `relanzar_con_rag_p3p4.ps1`), `elegir_json.py` y `cerrar_evaluacion.ps1` siguen en `scripts/`, que es la ruta que citan los registros de consola. Los modelos se configuran como en `main` (`.env` con `DEEPINFRA_API_KEY` para la nube; Ollama con `qwen3:8b` en local).

## Mapa de carpetas

| Carpeta | Contenido |
|---|---|
| `scripts/` | El pipeline (ingesta, índice, recuperación, verificación, clasificación, motor de reglas, dashboard, nube) y los scripts de los experimentos y de las corridas (`correr_*.ps1`) |
| `evaluacion/` | Evaluación determinista (`evaluar.py`, `p5.py`, `externas.py`, `tabla_comparativa.py`, `estabilidad.py`, juez), configs de las tablas (`config_*.json`) y ground truth: `ground_truth_v3.csv` y `espejos_conformes.csv` (P1–P4), `*_P5.*` (P5), `P<n>_trampas_v2.csv` y `P<n>_conformes_v2.csv` (P6–P12) |
| `evaluacion/Historico/` | Ground truth v1 (reemplazado por el v3) y el script que lo armaba |
| `evaluacion/diagnosticos/` | Etiquetas de los extras (`extras_pendientes_*.csv`), estabilidad de P3 y P4, curva de recuperación y figuras de embeddings, diagnósticos de recuperación híbrida y de recorte, medición de la v2 y verificación literal del ground truth |
| `evaluacion/diagnosticos/backup_1714/`, `p6p12/` | Copia de la curva del 2026-11-14 previa a la final; primer diagnóstico de P6–P12 (desacuerdos, detalle de trampas, pares sin clasificación) |
| `evaluacion/resultados_finales/` | Tablas y gráficos de la primera versión (v1), P1–P4, y comparación con la línea de base sin RAG (`config_final.json`) |
| `evaluacion/resultados_reeval/` | Tablas y gráficos de la reevaluación con la recuperación elegida, P1–P4, y diferencias de trampas entre configuraciones (`config_reeval.json`) |
| `evaluacion/resultados_p6p12/` | Tablas y gráficos de la prueba externa P6–P12 (`config_p6p12.json`) y `generalizacion.md`, la tabla que compara las cuatro etapas |
| `datos/BaseConocimiento/` | `Normativa/` (NORM_01–05, lo que se indexa) y `Lineamientos/` (NORM_06, NORM_07 y `criterios_empresa.json`, que nunca se indexan) |
| `datos/ProyectoAnalizar/` | Las ofertas P1–P12 (`.pdf`; P5–P9 también en `.docx`) |
| `datos/Resultados/<oferta>/` | Todas las corridas de cada oferta: `analisis_riesgos_*.json`, su dashboard `.html`, las evaluaciones (`evaluacion_*.md` y `.csv`), las etiquetas de los extras (`*_extras.csv`), los JSON de recuperación (`recuperacion_*.json`) y registros de consola |
| `datos/Resultados/estabilidad/` | Segunda corrida igual de P3 y P4 (gpt-oss-120b, perfil elegido) para la medida de estabilidad |
| `datos/Resultados/` (raíz) | Registros de consola de las corridas por lote (`*.txt`) y `recuperacion_elegido.json` |
| `docs/` | `INDICE_CORRIDAS.md`, los prompts de las etapas B4 y B5 (`prompts/`) y el logo |
| `tests/` | Suite de pytest, con `fixtures/` (incluida la copia de `criterios_empresa.json`) |
| `static/images/` | Imágenes del MVP y del dashboard |
| `.claude/` | Configuración del entorno de desarrollo y notas de avance de la etapa B4 |

`app.py`, en la raíz, es el MVP web (Flask).

## Las tres etapas de la evaluación

| Etapa | Ofertas | Para qué | Dónde está |
|---|---|---|---|
| Ajuste | P1–P2 | Con estas ofertas se ajustaron prompts, recuperación y reglas | Corridas en `datos/Resultados/P1_oferta_TBP01/` y `P2_oferta_PH400/`; tablas en `evaluacion/resultados_finales/` y `resultados_reeval/` (conjunto «P1–P2 desarrollo») |
| Validación | P3–P4 | Con estas se eligió la configuración y el modelo | Corridas en `datos/Resultados/P3_oferta_TV1600/`, `P4_oferta_TPE800/` y `estabilidad/`; tablas en `evaluacion/resultados_finales/` y `resultados_reeval/` (conjunto «P3–P4 prueba»); estabilidad en `evaluacion/diagnosticos/estabilidad_P*_gpt-oss-120b.md` |
| Prueba | P5 (ciega) y P6–P12 (externa, ofertas generadas con ChatGPT) | Una sola corrida con la configuración congelada (perfil elegido + gpt-oss-120b, esfuerzo de razonamiento bajo) | P5: corrida y evaluaciones (`evaluacion_P5_*.md`) en `datos/Resultados/P5_oferta_CMP5000/`, config `evaluacion/config_p5.json`; esta rama no tiene una carpeta de tablas para P5 (en `main` es `evaluacion/resultados_p5/`). P6–P12: corridas en `datos/Resultados/P6_…/` a `P12_…/`, tablas en `evaluacion/resultados_p6p12/`, diagnóstico en `evaluacion/diagnosticos/p6p12/` |

Las etiquetas de los extras de todas las etapas están en `evaluacion/diagnosticos/extras_pendientes_*.csv` y en el `<json>_extras.csv` de cada corrida oficial.
