# Índice de corridas

Todos los `analisis_riesgos_*.json` registrados en git en `datos/Resultados/` de la rama `kb-ferroviaria` (incluida `estabilidad/`), 63 en total. Generado con un script de un solo uso a partir de los nombres de `git ls-files datos/Resultados` y de las configs de `evaluacion/` (`config_final.json`, `config_reeval.json`, `config_p5.json`, `config_p6p12.json`); no se abrió ningún JSON.

- **Fecha y hora:** la marca del nombre del archivo (hora de inicio de la corrida).
- **Modelo y perfil:** salen del sufijo del nombre (`scripts/nube.py`, `sufijo_corrida`: `deepinfra-<modelo>[-thinking][-perfil][-humoN]`; `scripts/run_oferta.py`, `sufijo_local`: `local-<modelo>-<perfil>`). Sin sufijo es una corrida local de `scripts.main`, que no escribe el modelo ni el perfil en el nombre. Las primeras corridas en la nube no llevaban `-thinking` ni perfil en el nombre: la configuración que las usa (columna «Uso») dice cuál es (por ejemplo, `…_020326_deepinfra-qwen3-32b.json` es «Qwen3-32B con razonamiento»).
- **Uso:** la config, la configuración (fila de la tabla) y la oferta que lo usan; «(auto)» si lo resuelve una entrada «auto». «descartada / prueba»: ninguna config lo nombra ni lo resuelve. Un mismo JSON puede estar en varias configs (`config_reeval.json` repite las filas de v1 de `config_final.json`).
- **Entradas «auto»:** con la lógica de `scripts/elegir_json.py`. Por sufijo: el `analisis_riesgos_*_<sufijo>.json` más reciente de la carpeta (como la fecha de modificación no viaja con git, se usa la marca del nombre). Por condición: ver «Resolución de las entradas auto».

## P1

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-03 23:30:17 | sin sufijo (corrida local, `scripts.main`) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261103_233017.json` |
| 2026-11-05 01:25:38 | sin sufijo (corrida local, `scripts.main`) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261105_012538.json` |
| 2026-11-05 06:59:49 | sin sufijo (corrida local, `scripts.main`) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261105_065949.json` |
| 2026-11-05 18:45:05 | sin sufijo (corrida local, `scripts.main`) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261105_184505.json` |
| 2026-11-05 19:59:43 | sin sufijo (corrida local, `scripts.main`) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261105_195943.json` |
| 2026-11-08 01:44:00 | sin sufijo (corrida local, `scripts.main`) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261108_014400.json` |
| 2026-11-08 02:18:34 | sin sufijo (corrida local, `scripts.main`) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261108_021834.json` |
| 2026-11-08 02:25:35 | sin sufijo (corrida local, `scripts.main`) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261108_022535.json` |
| 2026-11-08 15:17:43 | sin sufijo (corrida local, `scripts.main`) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261108_151743.json` |
| 2026-11-08 15:17:43 | sin sufijo (corrida local, `scripts.main`); reclasificado sin LLM (`reclasificar.py`) | no figura | config_final · qwen3:8b local · P1<br>config_reeval · qwen3:8b local · P1 | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261108_151743_reclasificado.json` |
| 2026-11-08 22:54:41 | Qwen3-32B (DeepInfra); prueba de humo (10 pares) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261108_225441_deepinfra-qwen3-32b-humo10.json` |
| 2026-11-08 23:13:39 | Qwen3-32B (DeepInfra); prueba de humo (40 pares) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261108_231339_deepinfra-qwen3-32b-humo40.json` |
| 2026-11-08 23:30:06 | Qwen3-32B (DeepInfra) | no figura | config_final · Qwen3-32B · P1<br>config_reeval · Qwen3-32B · P1 | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261108_233006_deepinfra-qwen3-32b.json` |
| 2026-11-09 00:15:56 | Qwen3-235B-A22B-Instruct-2507 (DeepInfra); prueba de humo (10 pares) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261109_001556_deepinfra-qwen3-235b-a22b-instruct-2507-humo10.json` |
| 2026-11-09 00:33:14 | Qwen3-32B (DeepInfra); prueba de humo (10 pares) | no figura | descartada / prueba | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261109_003314_deepinfra-qwen3-32b-humo10.json` |
| 2026-11-09 02:03:26 | Qwen3-32B (DeepInfra) | no figura | config_final · Qwen3-32B con razonamiento · P1<br>config_reeval · Qwen3-32B con razonamiento · P1 | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261109_020326_deepinfra-qwen3-32b.json` |
| 2026-11-09 12:03:44 | Qwen3-32B con razonamiento (DeepInfra) | no figura | config_final · 32B con razonamiento + recuperación amplia · P1 | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261109_120344_deepinfra-qwen3-32b-thinking.json` |
| 2026-11-09 16:33:37 | sin sufijo (corrida local, `scripts.main`) | no figura | config_final · sin RAG (línea de base) · P1<br>config_reeval · sin RAG (línea de base) · P1 | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261109_163337.json` |
| 2026-11-14 13:40:02 | qwen3:8b (local, Ollama) | elegido | config_reeval · qwen3:8b local (elegida) · P1 (auto) | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261114_134002_local-qwen3-8b-elegido.json` |
| 2026-11-14 13:47:41 | Qwen3-32B (DeepInfra) | elegido | config_reeval · Qwen3-32B (elegida) · P1 (auto) | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261114_134741_deepinfra-qwen3-32b-elegido.json` |
| 2026-11-14 15:00:22 | gpt-oss-120b (DeepInfra) | elegido | config_reeval · gpt-oss-120b esfuerzo bajo (elegida) · P1 (auto) | `P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261114_150022_deepinfra-gpt-oss-120b-elegido.json` |

## P2

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-08 17:25:07 | sin sufijo (corrida local, `scripts.main`) | no figura | descartada / prueba | `P2_oferta_PH400/analisis_riesgos_P2_oferta_PH400_20261108_172507.json` |
| 2026-11-08 17:25:07 | sin sufijo (corrida local, `scripts.main`); reclasificado sin LLM (`reclasificar.py`) | no figura | config_final · qwen3:8b local · P2<br>config_reeval · qwen3:8b local · P2 | `P2_oferta_PH400/analisis_riesgos_P2_oferta_PH400_20261108_172507_reclasificado.json` |
| 2026-11-08 23:42:55 | Qwen3-32B (DeepInfra) | no figura | config_final · Qwen3-32B · P2<br>config_reeval · Qwen3-32B · P2 | `P2_oferta_PH400/analisis_riesgos_P2_oferta_PH400_20261108_234255_deepinfra-qwen3-32b.json` |
| 2026-11-09 02:46:12 | Qwen3-32B (DeepInfra) | no figura | config_final · Qwen3-32B con razonamiento · P2<br>config_reeval · Qwen3-32B con razonamiento · P2 | `P2_oferta_PH400/analisis_riesgos_P2_oferta_PH400_20261109_024612_deepinfra-qwen3-32b.json` |
| 2026-11-09 12:38:06 | Qwen3-32B con razonamiento (DeepInfra) | no figura | config_final · 32B con razonamiento + recuperación amplia · P2 | `P2_oferta_PH400/analisis_riesgos_P2_oferta_PH400_20261109_123806_deepinfra-qwen3-32b-thinking.json` |
| 2026-11-09 16:47:27 | sin sufijo (corrida local, `scripts.main`) | no figura | config_final · sin RAG (línea de base) · P2<br>config_reeval · sin RAG (línea de base) · P2 | `P2_oferta_PH400/analisis_riesgos_P2_oferta_PH400_20261109_164727.json` |
| 2026-11-14 13:54:00 | Qwen3-32B (DeepInfra) | elegido | config_reeval · Qwen3-32B (elegida) · P2 (auto) | `P2_oferta_PH400/analisis_riesgos_P2_oferta_PH400_20261114_135400_deepinfra-qwen3-32b-elegido.json` |
| 2026-11-14 15:26:34 | gpt-oss-120b (DeepInfra) | elegido | config_reeval · gpt-oss-120b esfuerzo bajo (elegida) · P2 (auto) | `P2_oferta_PH400/analisis_riesgos_P2_oferta_PH400_20261114_152634_deepinfra-gpt-oss-120b-elegido.json` |
| 2026-11-14 15:47:08 | qwen3:8b (local, Ollama) | elegido | config_reeval · qwen3:8b local (elegida) · P2 (auto) | `P2_oferta_PH400/analisis_riesgos_P2_oferta_PH400_20261114_154708_local-qwen3-8b-elegido.json` |

## P3

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-09 14:21:24 | Qwen3-32B (DeepInfra) | local | config_final · Qwen3-32B · P3<br>config_reeval · Qwen3-32B · P3 | `P3_oferta_TV1600/analisis_riesgos_P3_oferta_TV1600_20261109_142124_deepinfra-qwen3-32b-local.json` |
| 2026-11-09 15:30:30 | Qwen3-32B con razonamiento (DeepInfra) | local | config_final · Qwen3-32B con razonamiento · P3<br>config_reeval · Qwen3-32B con razonamiento · P3 | `P3_oferta_TV1600/analisis_riesgos_P3_oferta_TV1600_20261109_153030_deepinfra-qwen3-32b-thinking-local.json` |
| 2026-11-09 16:57:21 | sin sufijo (corrida local, `scripts.main`) | no figura | config_final · sin RAG (línea de base) · P3<br>config_reeval · sin RAG (línea de base) · P3 | `P3_oferta_TV1600/analisis_riesgos_P3_oferta_TV1600_20261109_165721.json` |
| 2026-11-09 17:26:47 | Qwen3-32B con razonamiento (DeepInfra) | amplio | config_final · 32B con razonamiento + recuperación amplia · P3 | `P3_oferta_TV1600/analisis_riesgos_P3_oferta_TV1600_20261109_172647_deepinfra-qwen3-32b-thinking-amplio.json` |
| 2026-11-09 17:34:18 | sin sufijo (corrida local, `scripts.main`) | no figura | config_final · qwen3:8b local · P3 (auto)<br>config_reeval · qwen3:8b local · P3 (auto) | `P3_oferta_TV1600/analisis_riesgos_P3_oferta_TV1600_20261109_173418.json` |
| 2026-11-14 14:00:35 | Qwen3-32B (DeepInfra) | elegido | config_reeval · Qwen3-32B (elegida) · P3 (auto) | `P3_oferta_TV1600/analisis_riesgos_P3_oferta_TV1600_20261114_140035_deepinfra-qwen3-32b-elegido.json` |
| 2026-11-14 15:57:54 | gpt-oss-120b (DeepInfra) | elegido | config_reeval · gpt-oss-120b esfuerzo bajo (elegida) · P3 (auto) | `P3_oferta_TV1600/analisis_riesgos_P3_oferta_TV1600_20261114_155754_deepinfra-gpt-oss-120b-elegido.json` |
| 2026-11-14 17:20:30 | qwen3:8b (local, Ollama) | elegido | config_reeval · qwen3:8b local (elegida) · P3 (auto) | `P3_oferta_TV1600/analisis_riesgos_P3_oferta_TV1600_20261114_172030_local-qwen3-8b-elegido.json` |

## P4

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-09 14:33:03 | Qwen3-32B (DeepInfra) | local | config_final · Qwen3-32B · P4<br>config_reeval · Qwen3-32B · P4 | `P4_oferta_TPE800/analisis_riesgos_P4_oferta_TPE800_20261109_143303_deepinfra-qwen3-32b-local.json` |
| 2026-11-09 16:20:24 | Qwen3-32B con razonamiento (DeepInfra) | local | config_final · Qwen3-32B con razonamiento · P4<br>config_reeval · Qwen3-32B con razonamiento · P4 | `P4_oferta_TPE800/analisis_riesgos_P4_oferta_TPE800_20261109_162024_deepinfra-qwen3-32b-thinking-local.json` |
| 2026-11-09 17:08:12 | sin sufijo (corrida local, `scripts.main`) | no figura | config_final · sin RAG (línea de base) · P4<br>config_reeval · sin RAG (línea de base) · P4 | `P4_oferta_TPE800/analisis_riesgos_P4_oferta_TPE800_20261109_170812.json` |
| 2026-11-09 18:27:05 | Qwen3-32B con razonamiento (DeepInfra) | amplio | config_final · 32B con razonamiento + recuperación amplia · P4 (auto) | `P4_oferta_TPE800/analisis_riesgos_P4_oferta_TPE800_20261109_182705_deepinfra-qwen3-32b-thinking-amplio.json` |
| 2026-11-09 18:56:33 | sin sufijo (corrida local, `scripts.main`) | no figura | config_final · qwen3:8b local · P4 (auto)<br>config_reeval · qwen3:8b local · P4 (auto) | `P4_oferta_TPE800/analisis_riesgos_P4_oferta_TPE800_20261109_185633.json` |
| 2026-11-14 14:06:26 | Qwen3-32B (DeepInfra) | elegido | config_reeval · Qwen3-32B (elegida) · P4 (auto) | `P4_oferta_TPE800/analisis_riesgos_P4_oferta_TPE800_20261114_140626_deepinfra-qwen3-32b-elegido.json` |
| 2026-11-14 16:31:32 | gpt-oss-120b (DeepInfra) | elegido | config_reeval · gpt-oss-120b esfuerzo bajo (elegida) · P4 (auto) | `P4_oferta_TPE800/analisis_riesgos_P4_oferta_TPE800_20261114_163132_deepinfra-gpt-oss-120b-elegido.json` |
| 2026-11-14 19:03:38 | qwen3:8b (local, Ollama) | elegido | config_reeval · qwen3:8b local (elegida) · P4 (auto) | `P4_oferta_TPE800/analisis_riesgos_P4_oferta_TPE800_20261114_190338_local-qwen3-8b-elegido.json` |

## P5

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-15 23:26:19 | gpt-oss-120b (DeepInfra) | elegido | config_p5 · gpt-oss-120b esfuerzo bajo (elegida) · P5 (auto) | `P5_oferta_CMP5000/analisis_riesgos_P5_oferta_CMP5000_20261115_232619_deepinfra-gpt-oss-120b-elegido.json` |

## P6

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-23 08:15:44 | gpt-oss-120b (DeepInfra) | elegido | config_p6p12 · gpt-oss-120b esfuerzo bajo (elegida) · P6 | `P6_oferta_BPD/analisis_riesgos_P6_oferta_BPD_20261123_081544_deepinfra-gpt-oss-120b-elegido.json` |

## P7

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-23 10:27:48 | gpt-oss-120b (DeepInfra) | elegido | descartada / prueba | `P7_oferta_PG25/analisis_riesgos_P7_oferta_PG25_20261123_102748_deepinfra-gpt-oss-120b-elegido.json` |
| 2026-11-23 19:38:27 | gpt-oss-120b (DeepInfra) | elegido | descartada / prueba | `P7_oferta_PG25/analisis_riesgos_P7_oferta_PG25_20261123_193827_deepinfra-gpt-oss-120b-elegido.json` |
| 2026-11-24 17:05:10 | gpt-oss-120b (DeepInfra); reintento de pares fallidos | elegido | config_p6p12 · gpt-oss-120b esfuerzo bajo (elegida) · P7 | `P7_oferta_PG25/analisis_riesgos_P7_oferta_PG25_20261124_170510_deepinfra-gpt-oss-120b-elegido-reintento.json` |

## P8

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-23 13:03:15 | gpt-oss-120b (DeepInfra) | elegido | descartada / prueba | `P8_oferta_IND/analisis_riesgos_P8_oferta_IND_20261123_130315_deepinfra-gpt-oss-120b-elegido.json` |
| 2026-11-23 21:56:09 | gpt-oss-120b (DeepInfra) | elegido | config_p6p12 · gpt-oss-120b esfuerzo bajo (elegida) · P8 | `P8_oferta_IND/analisis_riesgos_P8_oferta_IND_20261123_215609_deepinfra-gpt-oss-120b-elegido.json` |

## P9

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-23 14:35:11 | gpt-oss-120b (DeepInfra) | elegido | descartada / prueba | `P9_oferta_LAV/analisis_riesgos_P9_oferta_LAV_20261123_143511_deepinfra-gpt-oss-120b-elegido.json` |
| 2026-11-24 00:00:00 | gpt-oss-120b (DeepInfra) | elegido | config_p6p12 · gpt-oss-120b esfuerzo bajo (elegida) · P9 | `P9_oferta_LAV/analisis_riesgos_P9_oferta_LAV_20261124_000000_deepinfra-gpt-oss-120b-elegido.json` |

## P10

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-23 14:35:24 | gpt-oss-120b (DeepInfra) | elegido | descartada / prueba | `P10_oferta_TVP/analisis_riesgos_P10_oferta_TVP_20261123_143524_deepinfra-gpt-oss-120b-elegido.json` |
| 2026-11-24 01:59:09 | gpt-oss-120b (DeepInfra) | elegido | config_p6p12 · gpt-oss-120b esfuerzo bajo (elegida) · P10 | `P10_oferta_TVP/analisis_riesgos_P10_oferta_TVP_20261124_015909_deepinfra-gpt-oss-120b-elegido.json` |

## P11

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-23 14:35:36 | gpt-oss-120b (DeepInfra) | elegido | descartada / prueba | `P11_oferta_COL/analisis_riesgos_P11_oferta_COL_20261123_143536_deepinfra-gpt-oss-120b-elegido.json` |
| 2026-11-24 04:03:45 | gpt-oss-120b (DeepInfra) | elegido | config_p6p12 · gpt-oss-120b esfuerzo bajo (elegida) · P11 | `P11_oferta_COL/analisis_riesgos_P11_oferta_COL_20261124_040345_deepinfra-gpt-oss-120b-elegido.json` |

## P12

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-23 14:35:48 | gpt-oss-120b (DeepInfra) | elegido | descartada / prueba | `P12_oferta_MII/analisis_riesgos_P12_oferta_MII_20261123_143548_deepinfra-gpt-oss-120b-elegido.json` |
| 2026-11-24 05:43:34 | gpt-oss-120b (DeepInfra) | elegido | config_p6p12 · gpt-oss-120b esfuerzo bajo (elegida) · P12 | `P12_oferta_MII/analisis_riesgos_P12_oferta_MII_20261124_054334_deepinfra-gpt-oss-120b-elegido.json` |

## Estabilidad (`datos/Resultados/estabilidad/`)

| Fecha y hora | Modelo | Perfil | Uso | Archivo |
|---|---|---|---|---|
| 2026-11-16 01:11:29 | gpt-oss-120b (DeepInfra) | elegido | estabilidad (segunda corrida igual, `evaluacion/estabilidad.py`) | `estabilidad/P3_oferta_TV1600/analisis_riesgos_P3_oferta_TV1600_20261116_011129_deepinfra-gpt-oss-120b-elegido.json` |
| 2026-11-16 02:05:30 | gpt-oss-120b (DeepInfra) | elegido | estabilidad (segunda corrida igual, `evaluacion/estabilidad.py`) | `estabilidad/P4_oferta_TPE800/analisis_riesgos_P4_oferta_TPE800_20261116_020530_deepinfra-gpt-oss-120b-elegido.json` |

## Resolución de las entradas «auto» y observaciones

- config_final · qwen3:8b local · P3 (condición `rag_seccion`, modo `verificacion`): en `datos/Resultados/P3_oferta_TV1600` los únicos no excluidos por el nombre son `analisis_riesgos_P3_oferta_TV1600_20261109_165721.json`, `analisis_riesgos_P3_oferta_TV1600_20261109_173418.json`; `analisis_riesgos_P3_oferta_TV1600_20261109_165721.json` es la línea de base sin RAG (condición `sin_rag`), así que resuelve a `analisis_riesgos_P3_oferta_TV1600_20261109_173418.json`. Es también el único JSON de esa carpeta en `main` que no nombra ninguna otra entrada.
- config_final · qwen3:8b local · P4 (condición `rag_seccion`, modo `verificacion`): en `datos/Resultados/P4_oferta_TPE800` los únicos no excluidos por el nombre son `analisis_riesgos_P4_oferta_TPE800_20261109_170812.json`, `analisis_riesgos_P4_oferta_TPE800_20261109_185633.json`; `analisis_riesgos_P4_oferta_TPE800_20261109_170812.json` es la línea de base sin RAG (condición `sin_rag`), así que resuelve a `analisis_riesgos_P4_oferta_TPE800_20261109_185633.json`. Es también el único JSON de esa carpeta en `main` que no nombra ninguna otra entrada.
- config_reeval · Qwen3-32B con razonamiento (elegida) · P1 (sufijo `deepinfra-qwen3-32b-thinking-elegido`): ningún archivo en `datos/Resultados/P1_oferta_TBP01`; la configuración no tiene corrida para esa oferta.
- config_reeval · Qwen3-32B con razonamiento (elegida) · P2 (sufijo `deepinfra-qwen3-32b-thinking-elegido`): ningún archivo en `datos/Resultados/P2_oferta_PH400`; la configuración no tiene corrida para esa oferta.
- config_reeval · Qwen3-32B con razonamiento (elegida) · P3 (sufijo `deepinfra-qwen3-32b-thinking-elegido`): ningún archivo en `datos/Resultados/P3_oferta_TV1600`; la configuración no tiene corrida para esa oferta.
- config_reeval · Qwen3-32B con razonamiento (elegida) · P4 (sufijo `deepinfra-qwen3-32b-thinking-elegido`): ningún archivo en `datos/Resultados/P4_oferta_TPE800`; la configuración no tiene corrida para esa oferta.
- config_reeval · qwen3:8b local · P3 (condición `rag_seccion`, modo `verificacion`): en `datos/Resultados/P3_oferta_TV1600` los únicos no excluidos por el nombre son `analisis_riesgos_P3_oferta_TV1600_20261109_165721.json`, `analisis_riesgos_P3_oferta_TV1600_20261109_173418.json`; `analisis_riesgos_P3_oferta_TV1600_20261109_165721.json` es la línea de base sin RAG (condición `sin_rag`), así que resuelve a `analisis_riesgos_P3_oferta_TV1600_20261109_173418.json`. Es también el único JSON de esa carpeta en `main` que no nombra ninguna otra entrada.
- config_reeval · qwen3:8b local · P4 (condición `rag_seccion`, modo `verificacion`): en `datos/Resultados/P4_oferta_TPE800` los únicos no excluidos por el nombre son `analisis_riesgos_P4_oferta_TPE800_20261109_170812.json`, `analisis_riesgos_P4_oferta_TPE800_20261109_185633.json`; `analisis_riesgos_P4_oferta_TPE800_20261109_170812.json` es la línea de base sin RAG (condición `sin_rag`), así que resuelve a `analisis_riesgos_P4_oferta_TPE800_20261109_185633.json`. Es también el único JSON de esa carpeta en `main` que no nombra ninguna otra entrada.

## Resumen por oferta

| Oferta | Oficiales | Descartadas / prueba | Total |
|---|---|---|---|
| P1 | 8 | 13 | 21 |
| P2 | 8 | 1 | 9 |
| P3 | 8 | 0 | 8 |
| P4 | 8 | 0 | 8 |
| P5 | 1 | 0 | 1 |
| P6 | 1 | 0 | 1 |
| P7 | 1 | 2 | 3 |
| P8 | 1 | 1 | 2 |
| P9 | 1 | 1 | 2 |
| P10 | 1 | 1 | 2 |
| P11 | 1 | 1 | 2 |
| P12 | 1 | 1 | 2 |
| estabilidad | 2 | 0 | 2 |
| **Total** | **42** | **21** | **63** |

Oficiales: los que usa alguna config (o la medida de estabilidad). En `main` quedan exactamente esos JSON.
