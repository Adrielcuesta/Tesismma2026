# Datos

Los nombres de archivo salen de `git ls-files datos` (sin abrir los documentos). Los conteos de la base de conocimiento salen del chunker del pipeline
(`document_utils.cargar_kb_por_articulos`) y los del ground truth, de los cargadores de `evaluacion/evaluar.py` (`cargar_gt`, `cargar_espejos`).
Lo que el repositorio no registra (con qué modelo se generó cada dato y la revisión de `criterios_empresa.json` contra NORM_07) sale de la declaración del autor.

## Base de conocimiento: normativa (se indexa)

Carpeta `datos/BaseConocimiento/Normativa/`.

| Archivo | Norma |
|---|---|
| `NORM_01_reglamento.pdf` | NORM_01 |
| `NORM_02_Reglamento_Tecnico_BT_MT.pdf` | NORM_02 |
| `NORM_03_Protocolo_Izaje_Critico.pdf` | NORM_03 |
| `NORM_04_Reglamento_Tecnico_Galibos_Vias_SAT.pdf` | NORM_04 |
| `NORM_05_Estandares_Montaje_Mecanico_Oleohidraulica_Tolerancias.pdf` | NORM_05 |

- Se indexa un fragmento por artículo (`document_utils.chunkear_norma_por_articulos`; un artículo de más de `MAX_CHARS_ARTICULO = 3000` caracteres se parte en
  varias partes), con metadatos norma, artículo, título, página y parte.
- Tamaño: **410 fragmentos** (404 de artículos y 6 de preámbulo), **388 artículos** (norma, artículo) y **5 normas**. Los preámbulos se indexan pero la
  recuperación del modo verificación los descarta. Para recalcularlo: `python -m scripts.vector_db_manager --resumen`.
- Vectores: un vector BGE-M3 (`BAAI/bge-m3`, en CPU) por fragmento, es decir 410 vectores, en ChromaDB (`datos/ChromaDB_KB_Ferroviaria/`, colección
  `kb_ferroviaria_articulos`). El índice es un archivo generado: no se versiona y se construye con `python -m scripts.vector_db_manager --indexar`.
- Origen de las normas: generadas con ChatGPT (ver «Con qué se generó cada cosa»).

## Lineamientos de la empresa (no se indexan)

Carpeta `datos/BaseConocimiento/Lineamientos/`.

| Archivo | Contenido | Uso |
|---|---|---|
| `NORM_06_Estructura Organizacional.docx` | Estructura organizacional | El modelo nunca la recibe completa. Lo que hace falta de ella (responsables por norma y artículo) está en `criterios_empresa.json` |
| `NORM_07.docx` | Método de evaluación de riesgos | El LLM 2 recibe solo los capítulos y artículos que declara `criterios_empresa.json` (`texto_para_el_modelo`), cargados por `scripts/lineamientos.py` |
| `criterios_empresa.json` | Todos los parámetros de la empresa: umbral de brecha, probabilidad por fuente, rango de impacto por clase, matriz de nivel, consistencia, aceptabilidad, estrategia, responsables, RBS y solicitudes | Lo aplica `scripts/motor_riesgos.py`. Copia para los tests: `tests/fixtures/criterios_empresa.json` |

## Correspondencia entre `criterios_empresa.json` y NORM_07

Cada bloque de `criterios_empresa.json` declara en `articulo_origen` el artículo que lo define. La columna «Contenido» sale del JSON
(`tests/fixtures/criterios_empresa.json` es idéntico: mismo blob de git). La columna «Coincide» es la revisión del autor contra el texto de
`NORM_07.docx` y `NORM_06_Estructura Organizacional.docx`.

| Bloque del JSON | Artículo de origen | Contenido | Coincide |
|---|---|---|---|
| `texto_para_el_modelo` | NORM_07 cap. 2 y 3, Art. 4.3 | Capítulos 2 y 3 y Art. 4.3: lo único de NORM_07 que recibe el LLM 2 | Sí |
| `contenido_minimo_oferta` | NORM_07 Art. 2.6 (ítems) y Art. 3.2.a | 19 ítems por disciplina, 12 con `materia_critica = true` | Sí, los 19 ítems. La marca `materia_critica` es criterio del autor (ver abajo) |
| `probabilidad_por_fuente` | NORM_07 Art. 4.2 | DESVIO 4, EXCEPCION_NO_ACREDITADA 3, INFORMACION_FALTANTE 2 | Sí. Las probabilidades 5 y 1 no se modelan (ver abajo) |
| `umbral_brecha_relativa` | NORM_07 Art. 3.3.a y 3.4.a | 0,25 (25 %) | Sí |
| `rango_impacto_por_clase` | NORM_07 Art. 4.4 | Crítico 4–5, Mayor 3–4, Menor 1–2 | Sí |
| `matriz_nivel` | NORM_07 Art. 5.1 | Matriz 5 × 5 (probabilidad × impacto) → Bajo / Medio / Alto | Sí |
| `consistencia` | NORM_07 Art. 5.3 | Crítico, nivel mínimo Alto; Menor, nivel máximo Bajo | Sí |
| `estrategia_por_nivel` | NORM_07 Art. 7.3 | Alto → Evitar, Medio → Mitigar, Bajo → Aceptar | Sí. «Escalar» y la excepción del Art. 7.3 no se modelan (ver abajo) |
| `decision_aceptabilidad` | NORM_07 Art. 5.4 | No aceptable: algún Crítico de nivel Alto; Aceptable con condiciones: algún riesgo Alto o Medio; si no, Aceptable | Sí |
| `responsables` | NORM_06 cap. 2 y NORM_07 Art. 7.4 | NORM_01 y NORM_04 (salvo cap. 3) → Infraestructura y Vías; NORM_02 → Energía e Instalaciones Electromecánicas; NORM_03 → Seguridad Operacional y Salud Ocupacional; NORM_04 cap. 3 y NORM_05 → Material Rodante y Equipamiento de Talleres | Sí |
| `categorias_rbs` | NORM_07 Art. 6.3 | NORM_01 → RBS-1, NORM_02 → RBS-2, NORM_03 → RBS-3, NORM_04 cap. 3 → RBS-6, resto de NORM_04 → RBS-4, NORM_05 → RBS-5 | Simplificación declarada (ver abajo) |
| `solicitudes_al_oferente` | NORM_07 Art. 8.4 | DESVIO Crítico o Mayor → solicitud de modificación, antes de la adjudicación; EXCEPCION_NO_ACREDITADA → pedido de evidencia, antes de la adjudicación; DESVIO Menor → nota aclaratoria o ajuste, antes de la firma del contrato; INFORMACION_FALTANTE → consulta técnica, antes de la firma del contrato | Sí |

**Simplificaciones declaradas (RBS).** La RBS del JSON no incluye RBS-7 (documentación y gestión); la manipulación de subconjuntos de NORM_05 queda
en RBS-5 y no en RBS-3; los ensayos de puesta en servicio de NORM_02, NORM_03 y NORM_05 quedan en la categoría de su disciplina y no en RBS-6
(de NORM_04, el capítulo 3 sí va a RBS-6). Afecta solo la etiqueta de categoría y el agrupamiento de los riesgos Menores, no el recall, las falsas
alarmas, las brechas ni la precisión.

**Criterio del autor.** La marca `materia_critica` de los 19 ítems no es una tabla de NORM_07: aplica el Art. 3.6 (es crítica la materia cuyo dato
faltante impide verificar la seguridad de personas o la integridad estructural o de equipos). Con ella el Art. 3.6.4 clasifica la información faltante
como Mayor o Menor.

**No modelado** (queda a cargo del evaluador, Art. 8.5): las probabilidades 5 y 1 del Art. 4.2, la estrategia «Escalar» y la excepción del Art. 7.3.

**Nota pendiente.** La trampa P5-05-IF (grout sin tipo ni resistencia) figura como Menor en el ground truth de P5 (`mapa_trampas_P5.csv`), mientras
que el JSON marca «Tipo y resistencia del grout» como materia crítica, lo que la haría Mayor por el Art. 3.6. Queda pendiente de decisión del autor;
solo afecta el kappa de clase de P5.

## Ofertas

Carpeta `datos/ProyectoAnalizar/`. La etapa de cada oferta sale de `evaluacion/config_*.json` y de `evaluacion/generalizacion.py`.

| Oferta | Archivo(s) | Etapa |
|---|---|---|
| P1 | `P1_oferta_TBP01.pdf` | Ajuste: con P1–P2 se ajustaron prompts, recuperación y reglas |
| P2 | `P2_oferta_PH400.pdf` | Ajuste |
| P3 | `P3_oferta_TV1600.pdf` | Validación: con P3–P4 se eligió la configuración y el modelo |
| P4 | `P4_oferta_TPE800.pdf` | Validación |
| P5 | `P5_oferta_CMP5000.pdf` y `.docx` | Prueba ciega: una sola corrida con la configuración congelada |
| P6 | `P6_oferta_BPD.pdf` y `.docx` | Prueba externa (ofertas generadas con ChatGPT): una sola corrida con la configuración congelada |
| P7 | `P7_oferta_PG25.pdf` y `.docx` | Prueba externa |
| P8 | `P8_oferta_IND.pdf` y `.docx` | Prueba externa |
| P9 | `P9_oferta_LAV.pdf` y `.docx` | Prueba externa |
| P10 | `P10_oferta_TVP.pdf` | Prueba externa |
| P11 | `P11_oferta_COL.pdf` | Prueba externa |
| P12 | `P12_oferta_MII.pdf` | Prueba externa |

Las ofertas son sintéticas: cada una tiene trampas (incumplimientos sembrados) y casos conformes (frases que cumplen y no deben marcarse).
Las corridas oficiales usaron el `.pdf` (es el que nombran los comandos de `scripts/correr_*.ps1` y de los registros).

## Ground truth

Todo en `evaluacion/`. Solo lo leen `evaluar.py` (con `p5.py` y `externas.py`) y los tests: nunca la KB, el índice ni un prompt.

| Ofertas | Trampas | Casos conformes | Archivos |
|---|---|---|---|
| P1 | 15 | 32 | `ground_truth_v3.csv`, `espejos_conformes.csv` |
| P2 | 15 | 28 | ídem |
| P3 | 15 | 28 | ídem |
| P4 | 15 | 32 | ídem |
| P5 | 13 filas: 11 amenazas (las que cuenta el recall) y 2 oportunidades | 13 | `ground_truth_P5.json`, `controles_negativos_P5.json`, `mapa_trampas_P5.csv` |
| P6 | 15 | 24 | `P6_trampas_v2.csv`, `P6_conformes_v2.csv` |
| P7 | 15 | 22 | `P7_trampas_v2.csv`, `P7_conformes_v2.csv` |
| P8 | 15 | 25 | `P8_trampas_v2.csv`, `P8_conformes_v2.csv` |
| P9 | 15 | 21 | `P9_trampas_v2.csv`, `P9_conformes_v2.csv` |
| P10 | 15 | 25 | `P10_trampas_v2.csv`, `P10_conformes_v2.csv` |
| P11 | 15 | 24 | `P11_trampas_v2.csv`, `P11_conformes_v2.csv` |
| P12 | 15 | 25 | `P12_trampas_v2.csv`, `P12_conformes_v2.csv` |

Totales: P1–P4, 60 trampas y 120 casos conformes; P5, 11 trampas que cuentan y 13 casos conformes; P6–P12, 105 trampas y 166 casos conformes
(los mismos denominadores de `evaluacion/resultados_p6p12/generalizacion.md`).

### Columnas

- `ground_truth_v3.csv` (P1–P4, separador `;`): `id; oferta; seccion; fragmento_trampa; norma; articulo; articulos_equivalentes; fuente; condicion_critico; objeto_requisito; valor_ofertado; valor_exigido; tipo_limite; brecha_relativa; clase; regla_norm07; probabilidad; dimension_impacto; impacto; nivel; responsable; decision_adriel; nota`. Lo arma `evaluacion/build_gt_v3.py`.
- `espejos_conformes.csv` (P1–P4): `proyecto; seccion; cita_conforme; norma; articulo; espejo_de_trampa`.
- `ground_truth_P5.json`: `id, proyecto, tipo (amenaza | oportunidad), norma, articulo, fragmento_trampa, fuente_riesgo, clase_desvio, regla_norm07, titulo, enunciado, categoria_rbs, probabilidad, impacto, dimension_impacto, nivel, estrategia, accion, responsable, severidad_v1, cambio_respecto_v1, justificacion_cambio`.
- `controles_negativos_P5.json`: `id, proyecto, norma, articulo, veredicto_esperado, cita, seccion, motivo`.
- `mapa_trampas_P5.csv`: `id; proyecto; documento; seccion; fragmento_trampa; norma; articulo; severidad; responsable`.
- `P<n>_trampas_v2.csv` (P6–P12): `id; oferta; seccion; fragmento_trampa; norma; articulo; cita_articulo; severidad; fuente; clase; regla_norm07; probabilidad; impacto; nivel; responsable; descripcion_riesgo; accion_mitigacion`.
- `P<n>_conformes_v2.csv` (P6–P12): `id; oferta; seccion; frase; norma; articulo; tipo; motivo`.

El ground truth v1 (reemplazado por el v3) está en `experimentos/historico/ground_truth_v1/`.

## Resultados versionados (`datos/Resultados/`)

En `main` quedan solo las corridas oficiales, es decir, los JSON que nombran (o resuelven, en las entradas «auto») las configs de `evaluacion/`, y lo que
`tabla_comparativa` lee junto a ellos. Todo lo demás (corridas descartadas, pruebas de humo, dashboards, registros de consola, evaluaciones sueltas y `.zip`)
está en el histórico: rama `kb-ferroviaria`, tag `v1-historico-completo`.

| Qué | Para qué |
|---|---|
| 40 JSON `analisis_riesgos_*.json` de `config_final.json`, `config_reeval.json`, `config_p5.json` y `config_p6p12.json` (incluidos los 4 sin RAG) | Las tablas de la tesis |
| `<json>_extras.csv` (etiqueta de cada extra, columna `valido`), `<json>_juez.csv` y `<json>_juez_espejos.csv` de esos JSON | Precisión (columna «Precisión humana» de las tablas); columnas del juez de las tablas de v1 |
| 12 `recuperacion_elegido_*.json` (P1–P12) y `recuperacion_elegido.json` | Los pares que verificaron las corridas con el perfil elegido (los JSON de análisis guardan su sha256; `tabla_comparativa` los usa para la columna de recuperación y la sección de comparabilidad). Con ellos se puede repetir una corrida en la nube sin construir el índice de embeddings |
| `estabilidad/P3_…`, `estabilidad/P4_…` (2 JSON) | Segunda corrida igual de P3 y P4 para la medida de estabilidad (`evaluacion/diagnosticos/estabilidad_P*_gpt-oss-120b.md`) |

Las entradas «auto» de las configs eligen el JSON más reciente de la carpeta con esa condición o sufijo. Con la carpeta reducida a las corridas oficiales,
cada «auto» tiene un solo candidato, así que el resultado no depende de la fecha de los archivos (que cambia con cada `git clone`).
`python -m evaluacion.verificar_reproduccion` confirma que las tablas se reproducen (ver `docs/VERIFICACION.md`).

## Con qué se generó cada cosa

| Elemento | Modelo o procedimiento | Fuente |
|---|---|---|
| Normas NORM_01–05 y lineamiento NORM_06 | Generados con ChatGPT | declaración del autor |
| Lineamiento NORM_07, ofertas P1–P5 y su ground truth | Generados con Claude (Anthropic) | declaración del autor |
| Ofertas P6–P12 y su ground truth | Generados con ChatGPT y verificados contra las normas con asistencia de un LLM (en `config_p6p12.json` y en las tablas figura como «otro generador») | declaración del autor; `evaluacion/config_p6p12.json` |
| Clase, regla y responsable del ground truth v3 | Reglas de NORM_07 aplicadas por `evaluacion/build_gt_v3.py`, con la decisión del autor en la columna `decision_adriel` | `evaluacion/build_gt_v3.py` |
| Resultados v1 (P1–P4) | qwen3:8b local, Qwen3-32B (DeepInfra) con y sin razonamiento, y Qwen3-32B con razonamiento y el perfil `amplio`; línea de base sin RAG con qwen3:8b | `evaluacion/config_final.json`; la línea de base, `scripts/correr_final_local.ps1` |
| Resultados con la recuperación elegida (P1–P4) | qwen3:8b local, Qwen3-32B y gpt-oss-120b (DeepInfra, «Reasoning: low»), todos con los mismos pares | `evaluacion/config_reeval.json` |
| Resultados P5 y P6–P12 | gpt-oss-120b vía DeepInfra, perfil `elegido` (P7 con el reintento de pares fallidos, `…-elegido-reintento.json`) | `evaluacion/config_p5.json`, `evaluacion/config_p6p12.json` |
| Etiquetas de los extras (precisión) | Etiquetado asistido por un LLM con criterios definidos por el autor (ver «Etiquetado de los extras») | `evaluacion/diagnosticos/extras_pendientes_*.csv` y `<json>_extras.csv` |

## Etiquetado de los extras (precisión)

Los extras son las brechas que no corresponden a ninguna trampa del ground truth. Cada uno se etiquetó como VALIDA, DUDOSA o NO_VALIDA **con asistencia de un
LLM**, aplicando criterios definidos por el autor:
- deficiencia real de la oferta frente al artículo;
- etapa: el requisito tiene que ser exigible en la oferta (no en una etapa posterior);
- contenido mínimo de la oferta según el Art. 2.6 de NORM_07;
- una lista incompleta cuenta como pedido de aclaración.

La precisión que informan las tablas (columna «Precisión humana», nombre que le da el código) es (trampas encontradas + extras con `valido = sí`) / brechas.

| Ofertas | Criterio para DUDOSA | Lo que registran los archivos |
|---|---|---|
| P1–P5 | No quedó registro separado de los casos dudosos: la columna `valido` tiene solo sí/no, así que la precisión de P1–P5 no se puede desagregar en estricta y amplia | La columna `nota` de `extras_pendientes_gptoss_P1P2.csv`, `…_P3P4.csv` y `…_P5.csv` marca las preetiquetas del LLM. Ninguna fila quedó con etiqueta DUDOSA ni la menciona en la nota |
| P6–P12 | Estricto (DUDOSA = no válida), precisión oficial: 120/376. Amplio (DUDOSA = válida), como sensibilidad: 177/376 (47 %) | Mismo procedimiento. En `extras_pendientes_gpt-oss-120b-esfuerzo-bajo-elegida_P6P7P8P9P10P11P12.csv` no hay etiquetas DUDOSA: las 57 filas cuya nota la menciona están como NO_VALIDA; la cifra amplia las cuenta como válidas (120 + 57 = 177) |

Como en P1–P5 no se puede saber cómo se contaron los casos dudosos, la precisión de P1–P5 y la de P6–P12 no se comparan directamente. La revisión del autor
sobre una muestra de las etiquetas está pendiente. Las etiquetas pasan de los archivos unificados a cada `<json>_extras.csv` con `python -m evaluacion.aplicar_etiquetas`
(`--dudosa sí|no` fija cómo cuenta DUDOSA en `valido`).
