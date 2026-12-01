# Comparación de configuraciones

## P6–P12 (prueba externa, generador distinto)

| Configuración | Recall estricto (IC 95 %) | Recall@artículo | Falsas alarmas sobre casos conformes | Brechas / oferta | Brechas (total) | Riesgos agrupados / oferta | Precisión humana | Extras etiquetados | Precisión juez estricta | Precisión juez amplia | Control del juez (casos conformes NO_VALIDA) | Kappa de clase | Recall de Críticos | Tiempo (h:mm:ss) | Costo USD | Tokens entrada | Tokens salida |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gpt-oss-120b esfuerzo bajo (elegida) | 55/105 (52%; 43%–62%) | 96/105 (91%) | 19/166 (11%; 7%–17%) | 53.7 | 376 | 24.7 | 32% | 305/305 | n/d | n/d | n/d | 0.26 | 9/17 | 19:05:55 | 1.80 | 17.813.081 | 6.691.712 |

- Lectura, gpt-oss-120b esfuerzo bajo (elegida): precisión humana 32% = (55 trampas encontradas + 65 extras válidos) / 376 brechas; extras etiquetados 305/305.

Precisión humana: (trampas encontradas + extras con valido=sí) / brechas; solo se calcula si todos los extras del conjunto están etiquetados (sí/no), si no, n/d con la cobertura. Extras etiquetados: extras con valido sí/no / extras. Recall estricto: trampa encontrada con su frase y su artículo (o uno equivalente); IC de Wilson al 95 %. Precisión según el juez: (trampas encontradas + extras válidos) / brechas; estricta cuenta DUDOSA como no válida, amplia como válida; n/d si faltan veredictos. Control del juez: de las brechas que caen sobre casos conformes (falsos positivos conocidos), cuántas marcó NO_VALIDA (especificidad); n/d si no se corrió «juez --conformes». Falsas alarmas sobre casos conformes: casos conformes marcados como brecha / total de casos conformes. Costo USD: 0 en la corrida local. Kappa de clase: ponderado cuadrático, sobre las trampas encontradas.

## P6–P12 (prueba externa, generador distinto): detalle por oferta, gpt-oss-120b esfuerzo bajo (elegida)

| Oferta | Recall estricto (IC 95 %) | Falsas alarmas sobre casos conformes (IC 95 %) | Brechas (registro) | Riesgos agrupados | Pares sin respuesta |
|---|---|---|---|---|---|
| P6 | 8/15 (53%; 30%–75%) | 4/24 (17%; 7%–36%) | 41 | 27 | 1 |
| P7 | 7/15 (47%; 25%–70%) | 1/22 (5%; 1%–22%) | 53 | 22 | 0 |
| P8 | 6/15 (40%; 20%–64%) | 2/25 (8%; 2%–25%) | 55 | 24 | 0 |
| P9 | 10/15 (67%; 42%–85%) | 0/21 (0%; 0%–15%) | 53 | 26 | 0 |
| P10 | 9/15 (60%; 36%–80%) | 2/25 (8%; 2%–25%) | 42 | 23 | 0 |
| P11 | 6/15 (40%; 20%–64%) | 6/24 (25%; 12%–45%) | 69 | 26 | 0 |
| P12 | 9/15 (60%; 36%–80%) | 4/25 (16%; 6%–35%) | 63 | 25 | 0 |
| **Total P6+P7+P8+P9+P10+P11+P12** | 55/105 (52%; 43%–62%) | 19/166 (11%; 7%–17%) | 376 (53.7 / oferta) | 173 (24.7 / oferta) | 1 |

Análisis posterior (sensibilidad; la cifra principal sigue siendo el recall estricto):
- Recall por frase (fragmento de la trampa citado en su sección, con cualquier artículo): 77/105 (73%; 64%–81%)
- Recall estricto por severidad: Alta 20/35 (57%; 41%–72%); Media 23/35 (66%; 49%–79%); Baja 12/35 (34%; 21%–51%)


Prueba externa: ofertas escritas por otro generador, con su propio ground truth (P<n>_trampas_v2.csv y P<n>_conformes_v2.csv). Se evalúan con la misma lógica de detección que P1–P5 (frase y artículo) y se informan aparte: no se suman a P1–P5. Pares sin respuesta: pares (sección, artículo) que quedaron sin respuesta válida del modelo (tiempo agotado o formato inválido tras reintentar).

## Comparabilidad de la recuperación

Huella de los pares verificados (sha256 de sección, norma, artículo y parte; primeros 10 caracteres) y, entre paréntesis, los pares de cada oferta. Dos configuraciones con la misma huella verificaron exactamente los mismos pares.

| Configuración | Recuperación | P10 | P11 | P12 | P6 | P7 | P8 | P9 |
|---|---|---|---|---|---|---|---|---|
| gpt-oss-120b esfuerzo bajo (elegida) | embedding bge-m3, K_SUBSECCION=10, TOP_N=0, TOP_DENSA=10, tope=39 | `4a9c7f10fb` (515) | `f87d64b08c` (537) | `970a5ababa` (638) | `6afcdadc70` (473) | `91999ddcf5` (366) | `c074d0a056` (502) | `a58b8a1fe7` (559) |

Archivo de recuperación reusado (sha256, primeros 12 caracteres): gpt-oss-120b esfuerzo bajo (elegida): 0d3aed33e0c2, 152ec47ffe48, 4eb1b7c3dd63, a28a9f4f9c05, c0862f39d3ed, d0906764ae81, d09ef6ed1d64


## Intervalos de confianza (Wilson 95 %) y recall por oferta

| Configuración | Conjunto total | Recall total | Recall P3+P4 | Falsas alarmas | Precisión humana | Recall por oferta (rango) |
|---|---|---|---|---|---|---|
| gpt-oss-120b esfuerzo bajo (elegida) | P6+P7+P8+P9+P10+P11+P12 | 52 % [43–62] | n/d | 11 % [7–17] | 32 % [27–37] | P6 8/15, P7 7/15, P8 6/15, P9 10/15, P10 9/15, P11 6/15, P12 9/15 (rango 40–67 %) |

Formato: valor [IC 95 % de Wilson], en puntos. Recall total, falsas alarmas, precisión humana y recall por oferta salen del conjunto total de cada configuración (columna «Conjunto total»); Recall P3+P4, del conjunto P3+P4. El rango es el recall mínimo y máximo entre ofertas. Precisión humana n/d si faltan extras por etiquetar.
