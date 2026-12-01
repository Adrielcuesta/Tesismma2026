# Generalización: gpt-oss-120b esfuerzo bajo (elegida)

Misma configuración en los 4 grupos. Recall estricto (trampa encontrada con su frase y su artículo) y falsas alarmas sobre casos conformes, con IC 95 % de Wilson; precisión humana solo si todos los extras del grupo están etiquetados. Todo se calcula con evaluar() sobre los JSON listados abajo.

## Resultados por grupo

| Grupo | Ofertas | Recall estricto (IC 95 %) | Falsas alarmas sobre casos conformes (IC 95 %) | Precisión humana | Brechas / oferta |
|---|---|---|---|---|---|
| P1–P2 (ajuste: se ajustaron prompts, recuperación y reglas) | P1+P2 | 24/30 (80%; 63%–90%) | 3/60 (5%; 2%–14%) | 45/110 (41%; 32%–50%) | 55.0 |
| P3–P4 (validación: se eligió la configuración y el modelo) | P3+P4 | 23/30 (77%; 59%–88%) | 3/60 (5%; 2%–14%) | 32/76 (42%; 32%–53%) | 38.0 |
| P5 (prueba ciega: una sola corrida, mismo generador) | P5 | 8/11 (73%; 43%–90%) | 1/13 (8%; 1%–33%) | 20/50 (40%; 28%–54%) | 50.0 |
| P6–P12 (prueba externa: una sola corrida, otro generador) | P6+P7+P8+P9+P10+P11+P12 | 55/105 (52%; 43%–62%) | 19/166 (11%; 7%–17%) | 120/376 (32%; 27%–37%) | 53.7 |

## Recall por oferta

| Grupo | Oferta | Recall estricto (IC 95 %) | Falsas alarmas (IC 95 %) |
|---|---|---|---|
| P1–P2 | P1 | 13/15 (87%; 62%–96%) | 0/32 (0%; 0%–11%) |
| P1–P2 | P2 | 11/15 (73%; 48%–89%) | 3/28 (11%; 4%–27%) |
| P3–P4 | P3 | 10/15 (67%; 42%–85%) | 1/28 (4%; 1%–18%) |
| P3–P4 | P4 | 13/15 (87%; 62%–96%) | 2/32 (6%; 2%–20%) |
| P5 | P5 | 8/11 (73%; 43%–90%) | 1/13 (8%; 1%–33%) |
| P6–P12 | P6 | 8/15 (53%; 30%–75%) | 4/24 (17%; 7%–36%) |
| P6–P12 | P7 | 7/15 (47%; 25%–70%) | 1/22 (5%; 1%–22%) |
| P6–P12 | P8 | 6/15 (40%; 20%–64%) | 2/25 (8%; 2%–25%) |
| P6–P12 | P9 | 10/15 (67%; 42%–85%) | 0/21 (0%; 0%–15%) |
| P6–P12 | P10 | 9/15 (60%; 36%–80%) | 2/25 (8%; 2%–25%) |
| P6–P12 | P11 | 6/15 (40%; 20%–64%) | 6/24 (25%; 12%–45%) |
| P6–P12 | P12 | 9/15 (60%; 36%–80%) | 4/25 (16%; 6%–35%) |

## Fuente de cada oferta

Configs revisadas: config_final.json, config_p5.json, config_p6p12.json, config_reeval.json, config_tabla_ejemplo.json. Config con P1–P5 para esta configuración: ninguna; cada oferta se toma de la config que la trae (columna Config).

| Grupo | Oferta | Config | JSON |
|---|---|---|---|
| P1–P2 | P1 | config_reeval.json | datos/Resultados/P1_oferta_TBP01/analisis_riesgos_P1_oferta_TBP01_20261114_150022_deepinfra-gpt-oss-120b-elegido.json |
| P1–P2 | P2 | config_reeval.json | datos/Resultados/P2_oferta_PH400/analisis_riesgos_P2_oferta_PH400_20261114_152634_deepinfra-gpt-oss-120b-elegido.json |
| P3–P4 | P3 | config_reeval.json | datos/Resultados/P3_oferta_TV1600/analisis_riesgos_P3_oferta_TV1600_20261114_155754_deepinfra-gpt-oss-120b-elegido.json |
| P3–P4 | P4 | config_reeval.json | datos/Resultados/P4_oferta_TPE800/analisis_riesgos_P4_oferta_TPE800_20261114_163132_deepinfra-gpt-oss-120b-elegido.json |
| P5 | P5 | config_p5.json | datos/Resultados/P5_oferta_CMP5000/analisis_riesgos_P5_oferta_CMP5000_20261115_232619_deepinfra-gpt-oss-120b-elegido.json |
| P6–P12 | P6 | config_p6p12.json | datos/Resultados/P6_oferta_BPD/analisis_riesgos_P6_oferta_BPD_20261123_081544_deepinfra-gpt-oss-120b-elegido.json |
| P6–P12 | P7 | config_p6p12.json | datos/Resultados/P7_oferta_PG25/analisis_riesgos_P7_oferta_PG25_20261124_170510_deepinfra-gpt-oss-120b-elegido-reintento.json |
| P6–P12 | P8 | config_p6p12.json | datos/Resultados/P8_oferta_IND/analisis_riesgos_P8_oferta_IND_20261123_215609_deepinfra-gpt-oss-120b-elegido.json |
| P6–P12 | P9 | config_p6p12.json | datos/Resultados/P9_oferta_LAV/analisis_riesgos_P9_oferta_LAV_20261124_000000_deepinfra-gpt-oss-120b-elegido.json |
| P6–P12 | P10 | config_p6p12.json | datos/Resultados/P10_oferta_TVP/analisis_riesgos_P10_oferta_TVP_20261124_015909_deepinfra-gpt-oss-120b-elegido.json |
| P6–P12 | P11 | config_p6p12.json | datos/Resultados/P11_oferta_COL/analisis_riesgos_P11_oferta_COL_20261124_040345_deepinfra-gpt-oss-120b-elegido.json |
| P6–P12 | P12 | config_p6p12.json | datos/Resultados/P12_oferta_MII/analisis_riesgos_P12_oferta_MII_20261124_054334_deepinfra-gpt-oss-120b-elegido.json |

Firma común de las corridas (configuracion_analisis del JSON): perfil_recuperacion = elegido; huella_recuperacion = f38b4ca59784842d87602566962e1fa8357738c91e79d052d52d99ff6c8c356a; modelo_llm_usado = deepinfra:openai/gpt-oss-120b; razonamiento_esfuerzo = Reasoning: low; condicion = rag_verificacion; thinking_verificacion = False; temperature = 0; lineamientos = b7d171f017cb281f4939b936443caf87fa7965acbc84d968680d5451d0cd288a. Un grupo con alguna corrida de otra firma no se dibuja. El JSON no registra una versión del prompt; lo que sí registra es la huella de los lineamientos que recibe la clasificación (campo lineamientos), incluida en la firma.

## Notas

- P1–P2 se usaron para ajustar y P3–P4 para elegir la configuración; sus cifras son optimistas por construcción.
- P5 es la prueba ciega: una sola corrida con la configuración congelada.
- P6–P12 (prueba externa) vienen de otro generador de ofertas, con su propio ground truth; una sola corrida con la configuración congelada y la misma lógica de detección.
- Los denominadores de las falsas alarmas difieren entre grupos (casos conformes de cada oferta); comparar los intervalos, no solo el punto.
