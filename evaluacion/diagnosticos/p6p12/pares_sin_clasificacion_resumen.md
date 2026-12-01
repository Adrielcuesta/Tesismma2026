# Pares Incumple/Revisar sin brecha ni alerta: gpt-oss-120b esfuerzo bajo (elegida)

- Pares (sección, norma, artículo) con LLM1 = Incumple/Revisar que terminan sin brecha ni alerta: **2551** (364.4 por oferta).
- De esos, sin ninguna entrada de clasificación (llm2 = «—»): **675**.
- Pares en que la clave por campos y la de tmp_desacuerdos.py (id de la brecha) difieren: **0**.

## Por causa

| Causa | Pares | Trampas en esos pares | Trampas no encontradas (estado final) |
|---|---|---|---|
| clasificacion_no_es_riesgo | 1825 | 33 | 33 |
| sin_oraciones | 674 | 1 | 1 |
| clasificacion_descartada | 51 | 3 | 3 |
| ids_inexistentes_malformados | 1 | 0 | 0 |

## Pares sin clasificación (llm2 = «—») por oferta y causa

| Oferta | ids_inexistentes_malformados | ids_inexistentes_fuera_de_rango | sin_oraciones | inconsistente | otra_sin_clasificacion | Total |
|---|---|---|---|---|---|---|
| P6 | 0 | 0 | 74 | 0 | 0 | 74 |
| P7 | 0 | 0 | 61 | 0 | 0 | 61 |
| P8 | 1 | 0 | 99 | 0 | 0 | 100 |
| P9 | 0 | 0 | 106 | 0 | 0 | 106 |
| P10 | 0 | 0 | 95 | 0 | 0 | 95 |
| P11 | 0 | 0 | 100 | 0 | 0 | 100 |
| P12 | 0 | 0 | 139 | 0 | 0 | 139 |

## Trampas que caen en pares sin clasificación

| Oferta | Trampa | Severidad | Par | Causa | Detalle | Estado final | Pérdida (evaluar) |
|---|---|---|---|---|---|---|---|
| P10 | P10-05-A | Alta | S12 NORM_05 1.13 | sin_oraciones | sin oraciones de la oferta que respalden el veredicto | no | otra causa |

Causas: ver la cabecera de evaluacion/diagnostico_sin_clasificacion.py y evaluacion/diagnosticos/pares_sin_clasificacion.md.
