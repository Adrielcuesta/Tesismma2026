# Comparación de configuraciones

## P1–P2 desarrollo

| Configuración | Recall estricto (IC 95 %) | Recall@artículo | Falsas alarmas sobre casos conformes | Brechas / oferta | Brechas (total) | Riesgos agrupados / oferta | Precisión humana | Extras etiquetados | Precisión juez estricta | Precisión juez amplia | Control del juez (casos conformes NO_VALIDA) | Kappa de clase | Recall de Críticos | Tiempo (h:mm:ss) | Costo USD | Tokens entrada | Tokens salida |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3:8b local | 19/30 (63%; 46%–78%) | 24/30 (80%) | 13/60 (22%; 13%–34%) | 67.5 | 135 | 15.5 | n/d (cobertura 0/100) | 0/100 | n/d | n/d | 3/12 (25%) | 0.56 | 8/9 | 3:34:26 | 0.00 | 2.084.934 | 224.149 |
| Qwen3-32B | 20/30 (67%; 49%–81%) | 24/30 (80%) | 1/60 (2%; 0%–9%) | 44.0 | 88 | 23.0 | n/d (cobertura 0/66) | 0/66 | n/d | n/d | n/d | 0.14 | 7/9 | 0:28:17 | 0.19 | 1.804.051 | 180.535 |
| Qwen3-32B con razonamiento | 22/30 (73%; 56%–86%) | 24/30 (80%) | 5/60 (8%; 4%–18%) | 83.5 | 167 | 24.5 | n/d (cobertura 0/138) | 0/138 | n/d | n/d | n/d | 0.08 | 7/9 | 1:47:06 | 0.48 | 2.674.257 | 961.676 |
| 32B con razonamiento + recuperación amplia | 26/30 (87%; 70%–95%) | 26/30 (87%) | 5/60 (8%; 4%–18%) | 101.0 | 202 | 29.5 | n/d (cobertura 0/168) | 0/168 | n/d | n/d | n/d | 0.45 | 8/9 | 1:23:45 | 0.60 | 3.332.372 | 1.198.161 |

- Lectura, qwen3:8b local: precisión humana n/d: hay 0 de 100 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).
- Lectura, Qwen3-32B: precisión humana n/d: hay 0 de 66 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).
- Lectura, Qwen3-32B con razonamiento: precisión humana n/d: hay 0 de 138 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).
- Lectura, 32B con razonamiento + recuperación amplia: precisión humana n/d: hay 0 de 168 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).

## P3–P4 prueba

| Configuración | Recall estricto (IC 95 %) | Recall@artículo | Falsas alarmas sobre casos conformes | Brechas / oferta | Brechas (total) | Riesgos agrupados / oferta | Precisión humana | Extras etiquetados | Precisión juez estricta | Precisión juez amplia | Control del juez (casos conformes NO_VALIDA) | Kappa de clase | Recall de Críticos | Tiempo (h:mm:ss) | Costo USD | Tokens entrada | Tokens salida |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3:8b local | 19/30 (63%; 46%–78%) | 25/30 (83%) | 20/60 (33%; 23%–46%) | 68.5 | 137 | 16.0 | n/d (cobertura 0/98) | 0/98 | n/d | n/d | 10/20 (50%) | 0.24 | 4/7 | 2:44:03 | 0.00 | 1.945.750 | 209.512 |
| Qwen3-32B | 21/30 (70%; 52%–83%) | 25/30 (83%) | 0/60 (0%; 0%–6%) | 40.0 | 80 | 23.5 | n/d (cobertura 0/59) | 0/59 | n/d | n/d | n/d | 0.31 | 4/7 | 0:20:57 | 0.16 | 1.514.612 | 150.839 |
| Qwen3-32B con razonamiento | 20/30 (67%; 49%–81%) | 25/30 (83%) | 8/60 (13%; 7%–24%) | 65.0 | 130 | 26.0 | n/d (cobertura 0/102) | 0/102 | n/d | n/d | n/d | 0.21 | 5/7 | 1:45:59 | 0.41 | 2.207.284 | 831.058 |
| 32B con razonamiento + recuperación amplia | 22/30 (73%; 56%–86%) | 26/30 (87%) | 8/60 (13%; 7%–24%) | 81.0 | 162 | 29.0 | n/d (cobertura 0/132) | 0/132 | n/d | n/d | n/d | 0.18 | 4/7 | 2:05:40 | 0.50 | 2.703.623 | 1.029.648 |

- Lectura, qwen3:8b local: precisión humana n/d: hay 0 de 98 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).
- Lectura, Qwen3-32B: precisión humana n/d: hay 0 de 59 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).
- Lectura, Qwen3-32B con razonamiento: precisión humana n/d: hay 0 de 102 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).
- Lectura, 32B con razonamiento + recuperación amplia: precisión humana n/d: hay 0 de 132 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).

## P1–P4 total

| Configuración | Recall estricto (IC 95 %) | Recall@artículo | Falsas alarmas sobre casos conformes | Brechas / oferta | Brechas (total) | Riesgos agrupados / oferta | Precisión humana | Extras etiquetados | Precisión juez estricta | Precisión juez amplia | Control del juez (casos conformes NO_VALIDA) | Kappa de clase | Recall de Críticos | Tiempo (h:mm:ss) | Costo USD | Tokens entrada | Tokens salida |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3:8b local | 38/60 (63%; 51%–74%) | 49/60 (82%) | 33/120 (28%; 20%–36%) | 68.0 | 272 | 15.8 | n/d (cobertura 0/198) | 0/198 | n/d | n/d | 13/32 (41%) | 0.38 | 12/16 | 6:18:30 | 0.00 | 4.030.684 | 433.661 |
| Qwen3-32B | 41/60 (68%; 56%–79%) | 49/60 (82%) | 1/120 (1%; 0%–5%) | 42.0 | 168 | 23.2 | n/d (cobertura 0/125) | 0/125 | n/d | n/d | n/d | 0.26 | 11/16 | 0:49:14 | 0.36 | 3.318.663 | 331.374 |
| Qwen3-32B con razonamiento | 42/60 (70%; 57%–80%) | 49/60 (82%) | 13/120 (11%; 6%–18%) | 74.2 | 297 | 25.2 | n/d (cobertura 0/240) | 0/240 | n/d | n/d | n/d | 0.15 | 12/16 | 3:33:05 | 0.89 | 4.881.541 | 1.792.734 |
| 32B con razonamiento + recuperación amplia | 48/60 (80%; 68%–88%) | 52/60 (87%) | 13/120 (11%; 6%–18%) | 91.0 | 364 | 29.2 | n/d (cobertura 0/300) | 0/300 | n/d | n/d | n/d | 0.29 | 12/16 | 3:29:25 | 1.11 | 6.035.995 | 2.227.809 |

- Lectura, qwen3:8b local: precisión humana n/d: hay 0 de 198 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).
- Lectura, Qwen3-32B: precisión humana n/d: hay 0 de 125 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).
- Lectura, Qwen3-32B con razonamiento: precisión humana n/d: hay 0 de 240 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).
- Lectura, 32B con razonamiento + recuperación amplia: precisión humana n/d: hay 0 de 300 extras etiquetados; hay que etiquetar el resto (columna valido de los <json>_extras.csv).

Precisión humana: (trampas encontradas + extras con valido=sí) / brechas; solo se calcula si todos los extras del conjunto están etiquetados (sí/no), si no, n/d con la cobertura. Extras etiquetados: extras con valido sí/no / extras. Recall estricto: trampa encontrada con su frase y su artículo (o uno equivalente); IC de Wilson al 95 %. Precisión según el juez: (trampas encontradas + extras válidos) / brechas; estricta cuenta DUDOSA como no válida, amplia como válida; n/d si faltan veredictos. Control del juez: de las brechas que caen sobre casos conformes (falsos positivos conocidos), cuántas marcó NO_VALIDA (especificidad); n/d si no se corrió «juez --conformes». Falsas alarmas sobre casos conformes: casos conformes marcados como brecha / total de casos conformes. Costo USD: 0 en la corrida local. Kappa de clase: ponderado cuadrático, sobre las trampas encontradas.

## Comparabilidad de la recuperación

Huella de los pares verificados (sha256 de sección, norma, artículo y parte; primeros 10 caracteres) y, entre paréntesis, los pares de cada oferta. Dos configuraciones con la misma huella verificaron exactamente los mismos pares.

| Configuración | Recuperación | P1 | P2 | P3 | P4 |
|---|---|---|---|---|---|
| qwen3:8b local | embedding bge-m3, K_SUBSECCION=10, TOP_N=5, TOP_DENSA=5, tope=25 | `525d95df70` (303) | `89f077d757` (213) | `f2fdde25f1` (219) | `8d7229b2aa` (225) |
| Qwen3-32B | embedding bge-m3, K_SUBSECCION=10, TOP_N=5, TOP_DENSA=5, tope=25 | `525d95df70` (303) | `89f077d757` (213) | `f2fdde25f1` (219) | `8d7229b2aa` (225) |
| Qwen3-32B con razonamiento | embedding bge-m3, K_SUBSECCION=10, TOP_N=5, TOP_DENSA=5, tope=25 | `525d95df70` (303) | `89f077d757` (213) | `f2fdde25f1` (219) | `8d7229b2aa` (225) |
| 32B con razonamiento + recuperación amplia | embedding bge-m3, K_SUBSECCION=20, TOP_N=8, TOP_DENSA=5, tope=30 | `253aeba823` (385) | `61f4e4c86f` (273) | `e1e3107769` (278) | `aaa15f0528` (279) |

**AVISO (P1–P2 desarrollo, P1):** las configuraciones comparan recuperaciones distintas: `525d95df70`: qwen3:8b local, Qwen3-32B, Qwen3-32B con razonamiento | `253aeba823`: 32B con razonamiento + recuperación amplia
**AVISO (P1–P2 desarrollo, P2):** las configuraciones comparan recuperaciones distintas: `89f077d757`: qwen3:8b local, Qwen3-32B, Qwen3-32B con razonamiento | `61f4e4c86f`: 32B con razonamiento + recuperación amplia
**AVISO (P3–P4 prueba, P3):** las configuraciones comparan recuperaciones distintas: `f2fdde25f1`: qwen3:8b local, Qwen3-32B, Qwen3-32B con razonamiento | `e1e3107769`: 32B con razonamiento + recuperación amplia
**AVISO (P3–P4 prueba, P4):** las configuraciones comparan recuperaciones distintas: `8d7229b2aa`: qwen3:8b local, Qwen3-32B, Qwen3-32B con razonamiento | `aaa15f0528`: 32B con razonamiento + recuperación amplia
**AVISO (P1–P4 total, P1):** las configuraciones comparan recuperaciones distintas: `525d95df70`: qwen3:8b local, Qwen3-32B, Qwen3-32B con razonamiento | `253aeba823`: 32B con razonamiento + recuperación amplia
**AVISO (P1–P4 total, P2):** las configuraciones comparan recuperaciones distintas: `89f077d757`: qwen3:8b local, Qwen3-32B, Qwen3-32B con razonamiento | `61f4e4c86f`: 32B con razonamiento + recuperación amplia
**AVISO (P1–P4 total, P3):** las configuraciones comparan recuperaciones distintas: `f2fdde25f1`: qwen3:8b local, Qwen3-32B, Qwen3-32B con razonamiento | `e1e3107769`: 32B con razonamiento + recuperación amplia
**AVISO (P1–P4 total, P4):** las configuraciones comparan recuperaciones distintas: `8d7229b2aa`: qwen3:8b local, Qwen3-32B, Qwen3-32B con razonamiento | `aaa15f0528`: 32B con razonamiento + recuperación amplia

## Intervalos de confianza (Wilson 95 %) y recall por oferta

| Configuración | Conjunto total | Recall total | Recall P3+P4 | Falsas alarmas | Precisión humana | Recall por oferta (rango) |
|---|---|---|---|---|---|---|
| qwen3:8b local | P1+P2+P3+P4 | 63 % [51–74] | 63 % [46–78] | 28 % [20–36] | n/d | P1 10/15, P2 9/15, P3 8/15, P4 11/15 (rango 53–73 %) |
| Qwen3-32B | P1+P2+P3+P4 | 68 % [56–79] | 70 % [52–83] | 1 % [0–5] | n/d | P1 11/15, P2 9/15, P3 9/15, P4 12/15 (rango 60–80 %) |
| Qwen3-32B con razonamiento | P1+P2+P3+P4 | 70 % [57–80] | 67 % [49–81] | 11 % [6–18] | n/d | P1 13/15, P2 9/15, P3 9/15, P4 11/15 (rango 60–87 %) |
| 32B con razonamiento + recuperación amplia | P1+P2+P3+P4 | 80 % [68–88] | 73 % [56–86] | 11 % [6–18] | n/d | P1 13/15, P2 13/15, P3 9/15, P4 13/15 (rango 60–87 %) |

Formato: valor [IC 95 % de Wilson], en puntos. Recall total, falsas alarmas, precisión humana y recall por oferta salen del conjunto total de cada configuración (columna «Conjunto total»); Recall P3+P4, del conjunto P3+P4. El rango es el recall mínimo y máximo entre ofertas. Precisión humana n/d si faltan extras por etiquetar.
