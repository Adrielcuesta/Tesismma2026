# Verificación de la reproducción de las cifras

Generado por `python -m evaluacion.verificar_reproduccion` (sin modelos ni API). Cada tabla se regenera con `evaluacion.tabla_comparativa` a partir de los JSON de `datos/Resultados/` de esta rama y se compara con la tabla guardada en el histórico (`git show v1-historico-completo:<ruta>`).

Métricas clave que tienen que coincidir exactamente: `encontradas`, `trampas`, `recall`, `recall_articulo`, `falsas_alarmas`, `espejos`, `brechas_total`, `brechas_por_oferta`, `precision_humana`, `precision_humana_k`, `extras_etiquetados`, `extras_total`, `kappa_clase`, `criticos_n`, `criticos_encontrados`.

## v1: P1–P4, cuatro configuraciones (ajuste y validación)

- Config: `evaluacion/config_final.json`
- Tabla histórica: `evaluacion/resultados_finales/tabla_comparativa.csv`
- Resultado: **IGUAL, con 1 diferencia explicada** (12 filas comparadas; diferencias en métricas clave sin explicar: 0; celdas con diferencia explicada: 2; filas que faltan: 0)

| Configuración | Conjunto | Recall estricto | Falsas alarmas | Brechas | Precisión humana | Kappa | Críticos |
|---|---|---|---|---|---|---|---|
| qwen3:8b local | P1–P2 desarrollo | 19/30 | 13/60 | 135 | n/d (0/100 extras etiquetados) | 0.56 | 8/9 |
| Qwen3-32B | P1–P2 desarrollo | 20/30 | 1/60 | 88 | n/d (0/66 extras etiquetados) | 0.14 | 7/9 |
| Qwen3-32B con razonamiento | P1–P2 desarrollo | 22/30 | 5/60 | 167 | n/d (0/138 extras etiquetados) | 0.08 | 7/9 |
| 32B con razonamiento + recuperación amplia | P1–P2 desarrollo | 26/30 | 5/60 | 202 | n/d (0/168 extras etiquetados) | 0.45 | 8/9 |
| qwen3:8b local | P3–P4 prueba | 19/30 | 20/60 | 137 | n/d (0/98 extras etiquetados) | 0.24 | 4/7 |
| Qwen3-32B | P3–P4 prueba | 21/30 | 0/60 | 80 | n/d (0/59 extras etiquetados) | 0.31 | 4/7 |
| Qwen3-32B con razonamiento | P3–P4 prueba | 20/30 | 8/60 | 130 | n/d (0/102 extras etiquetados) | 0.21 | 5/7 |
| 32B con razonamiento + recuperación amplia | P3–P4 prueba | 22/30 | 8/60 | 162 | n/d (0/132 extras etiquetados) | 0.18 | 4/7 |
| qwen3:8b local | P1–P4 total | 38/60 | 33/120 | 272 | n/d (0/198 extras etiquetados) | 0.38 | 12/16 |
| Qwen3-32B | P1–P4 total | 41/60 | 1/120 | 168 | n/d (0/125 extras etiquetados) | 0.26 | 11/16 |
| Qwen3-32B con razonamiento | P1–P4 total | 42/60 | 13/120 | 297 | n/d (0/240 extras etiquetados) | 0.15 | 12/16 |
| 32B con razonamiento + recuperación amplia | P1–P4 total | 48/60 | 13/120 | 364 | n/d (0/300 extras etiquetados) | 0.29 | 12/16 |

- Diferencia explicada en qwen3:8b local / P1–P2 desarrollo, `falsas_alarmas`: histórico '12', ahora '13'
- Diferencia explicada en qwen3:8b local / P1–P4 total, `falsas_alarmas`: histórico '32', ahora '33'
- Causa conocida y aceptada: Corrección de la normalización del evaluador (commit 8c7c095, 14-11-2026): `evaluar.norm` trata «|» (celdas de tabla) como espacio. La tabla de v1 del histórico se guardó antes de ese cambio; con la normalización actual se reconoce un caso conforme más de P1 marcado como brecha por «qwen3:8b local» (P1: 5 → 6 falsas alarmas; P1–P2: 12 → 13; P1–P4: 32 → 33; cambian también sus IC). Es el mismo JSON: la tabla de la reevaluación, guardada después de ese cambio, ya traía 13 y 33. No es efecto de la limpieza del repositorio. Aceptada por el autor el 01-12-2026: vale 13, y `evaluacion/resultados_finales/` se regeneró con el código actual.
- Otras columnas con diferencias (no son métricas clave): falsas_ic_inf, falsas_ic_sup
- Columnas que la tabla histórica no tenía: brechas_total, pares_por_oferta, precision_humana, precision_humana_k, extras_etiquetados, extras_total, perfil_recuperacion, precision_humana_n, precision_humana_ic_inf, precision_humana_ic_sup, recall_por_oferta, recall_oferta_min, recall_oferta_max

## Reevaluación con la recuperación elegida: P1–P4 (ajuste y validación)

- Config: `evaluacion/config_reeval.json`
- Tabla histórica: `evaluacion/resultados_reeval/tabla_comparativa.csv`
- Resultado: **IGUAL** (18 filas comparadas; diferencias en métricas clave sin explicar: 0; celdas con diferencia explicada: 0; filas que faltan: 0)

| Configuración | Conjunto | Recall estricto | Falsas alarmas | Brechas | Precisión humana | Kappa | Críticos |
|---|---|---|---|---|---|---|---|
| qwen3:8b local (elegida) | P1–P2 desarrollo | 23/30 | 15/60 | 173 | n/d (0/132 extras etiquetados) | 0.54 | 8/9 |
| Qwen3-32B (elegida) | P1–P2 desarrollo | 23/30 | 0/60 | 126 | n/d (0/101 extras etiquetados) | 0.25 | 8/9 |
| gpt-oss-120b esfuerzo bajo (elegida) | P1–P2 desarrollo | 24/30 | 3/60 | 110 | 45/110 | 0.29 | 7/9 |
| qwen3:8b local | P1–P2 desarrollo | 19/30 | 13/60 | 135 | n/d (0/100 extras etiquetados) | 0.56 | 8/9 |
| Qwen3-32B | P1–P2 desarrollo | 20/30 | 1/60 | 88 | n/d (0/66 extras etiquetados) | 0.14 | 7/9 |
| Qwen3-32B con razonamiento | P1–P2 desarrollo | 22/30 | 5/60 | 167 | n/d (0/138 extras etiquetados) | 0.08 | 7/9 |
| qwen3:8b local (elegida) | P3–P4 prueba (segunda evaluación: el conjunto ya fue visto en v1) | 19/30 | 20/60 | 169 | n/d (0/129 extras etiquetados) | 0.24 | 4/7 |
| Qwen3-32B (elegida) | P3–P4 prueba (segunda evaluación: el conjunto ya fue visto en v1) | 19/30 | 1/60 | 113 | n/d (0/93 extras etiquetados) | 0.44 | 3/7 |
| gpt-oss-120b esfuerzo bajo (elegida) | P3–P4 prueba (segunda evaluación: el conjunto ya fue visto en v1) | 23/30 | 3/60 | 76 | 32/76 | 0.28 | 6/7 |
| qwen3:8b local | P3–P4 prueba (segunda evaluación: el conjunto ya fue visto en v1) | 19/30 | 20/60 | 137 | n/d (0/98 extras etiquetados) | 0.24 | 4/7 |
| Qwen3-32B | P3–P4 prueba (segunda evaluación: el conjunto ya fue visto en v1) | 21/30 | 0/60 | 80 | n/d (0/59 extras etiquetados) | 0.31 | 4/7 |
| Qwen3-32B con razonamiento | P3–P4 prueba (segunda evaluación: el conjunto ya fue visto en v1) | 20/30 | 8/60 | 130 | n/d (0/102 extras etiquetados) | 0.21 | 5/7 |
| qwen3:8b local (elegida) | P1–P4 total | 42/60 | 35/120 | 342 | n/d (0/261 extras etiquetados) | 0.39 | 12/16 |
| Qwen3-32B (elegida) | P1–P4 total | 42/60 | 1/120 | 239 | n/d (0/194 extras etiquetados) | 0.36 | 11/16 |
| gpt-oss-120b esfuerzo bajo (elegida) | P1–P4 total | 47/60 | 6/120 | 186 | 77/186 | 0.27 | 13/16 |
| qwen3:8b local | P1–P4 total | 38/60 | 33/120 | 272 | n/d (0/198 extras etiquetados) | 0.38 | 12/16 |
| Qwen3-32B | P1–P4 total | 41/60 | 1/120 | 168 | n/d (0/125 extras etiquetados) | 0.26 | 11/16 |
| Qwen3-32B con razonamiento | P1–P4 total | 42/60 | 13/120 | 297 | n/d (0/240 extras etiquetados) | 0.15 | 12/16 |


## Prueba externa P6–P12

- Config: `evaluacion/config_p6p12.json`
- Tabla histórica: `evaluacion/resultados_p6p12/tabla_comparativa.csv`
- Resultado: **IGUAL** (1 filas comparadas; diferencias en métricas clave sin explicar: 0; celdas con diferencia explicada: 0; filas que faltan: 0)

| Configuración | Conjunto | Recall estricto | Falsas alarmas | Brechas | Precisión humana | Kappa | Críticos |
|---|---|---|---|---|---|---|---|
| gpt-oss-120b esfuerzo bajo (elegida) | P6–P12 (prueba externa, generador distinto) | 55/105 | 19/166 | 376 | 120/376 | 0.26 | 9/17 |


## Prueba ciega P5

- Config: `evaluacion/config_p5.json`
- Referencia histórica: `datos/Resultados/P5_oferta_CMP5000/evaluacion_P5_20261116_000148.csv` (CSV por trampa de `evaluar.py`; en el histórico no hay `tabla_comparativa.csv` de P5)
- Resultado: **IGUAL** (11 trampas; diferencias de estado o pérdida: 0)

| Configuración | Conjunto | Recall estricto | Falsas alarmas | Brechas | Precisión humana | Kappa | Críticos |
|---|---|---|---|---|---|---|---|
| gpt-oss-120b esfuerzo bajo (elegida) | P5 ciego | 8/11 | 1/13 | 50 | 20/50 | 0.33 | 3/3 |


## Conclusión

Todas las métricas clave coinciden con el histórico, salvo 1 diferencia explicada y aceptada por el autor (ver arriba).
