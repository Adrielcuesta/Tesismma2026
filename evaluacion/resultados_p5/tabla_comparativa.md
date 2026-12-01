# Comparación de configuraciones

## P5 ciego

| Configuración | Recall estricto (IC 95 %) | Recall@artículo | Falsas alarmas sobre casos conformes | Brechas / oferta | Brechas (total) | Riesgos agrupados / oferta | Precisión humana | Extras etiquetados | Precisión juez estricta | Precisión juez amplia | Control del juez (casos conformes NO_VALIDA) | Kappa de clase | Recall de Críticos | Tiempo (h:mm:ss) | Costo USD | Tokens entrada | Tokens salida |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gpt-oss-120b esfuerzo bajo (elegida) | 8/11 (73%; 43%–90%) | 10/11 (91%) | 1/13 (8%; 1%–33%) | 50.0 | 50 | 20.0 | 40% | 41/41 | n/d | n/d | n/d | 0.33 | 3/3 | 0:46:48 | 0.16 | 1.502.526 | 592.526 |

- Lectura, gpt-oss-120b esfuerzo bajo (elegida): precisión humana 40% = (8 trampas encontradas + 12 extras válidos) / 50 brechas; extras etiquetados 41/41.

Precisión humana: (trampas encontradas + extras con valido=sí) / brechas; solo se calcula si todos los extras del conjunto están etiquetados (sí/no), si no, n/d con la cobertura. Extras etiquetados: extras con valido sí/no / extras. Recall estricto: trampa encontrada con su frase y su artículo (o uno equivalente); IC de Wilson al 95 %. Precisión según el juez: (trampas encontradas + extras válidos) / brechas; estricta cuenta DUDOSA como no válida, amplia como válida; n/d si faltan veredictos. Control del juez: de las brechas que caen sobre casos conformes (falsos positivos conocidos), cuántas marcó NO_VALIDA (especificidad); n/d si no se corrió «juez --conformes». Falsas alarmas sobre casos conformes: casos conformes marcados como brecha / total de casos conformes. Costo USD: 0 en la corrida local. Kappa de clase: ponderado cuadrático, sobre las trampas encontradas.

## Comparabilidad de la recuperación

Huella de los pares verificados (sha256 de sección, norma, artículo y parte; primeros 10 caracteres) y, entre paréntesis, los pares de cada oferta. Dos configuraciones con la misma huella verificaron exactamente los mismos pares.

| Configuración | Recuperación | P5 |
|---|---|---|
| gpt-oss-120b esfuerzo bajo (elegida) | embedding bge-m3, K_SUBSECCION=10, TOP_N=0, TOP_DENSA=10, tope=39 | `3283b8dce9` (294) |

Archivo de recuperación reusado (sha256, primeros 12 caracteres): gpt-oss-120b esfuerzo bajo (elegida): bebd753caf9b


## Intervalos de confianza (Wilson 95 %) y recall por oferta

| Configuración | Conjunto total | Recall total | Recall P3+P4 | Falsas alarmas | Precisión humana | Recall por oferta (rango) |
|---|---|---|---|---|---|---|
| gpt-oss-120b esfuerzo bajo (elegida) | P5 | 73 % [43–90] | n/d | 8 % [1–33] | 40 % [28–54] | P5 8/11 (rango 73–73 %) |

Formato: valor [IC 95 % de Wilson], en puntos. Recall total, falsas alarmas, precisión humana y recall por oferta salen del conjunto total de cada configuración (columna «Conjunto total»); Recall P3+P4, del conjunto P3+P4. El rango es el recall mínimo y máximo entre ofertas. Precisión humana n/d si faltan extras por etiquetar.
