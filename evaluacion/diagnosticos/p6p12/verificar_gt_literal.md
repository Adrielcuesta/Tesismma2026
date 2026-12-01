# Verificación del ground truth contra el texto de las ofertas

Niveles: **literal** (la frase tal cual está en el texto extraído de la oferta), **normalizada** (sin mayúsculas ni acentos, «|» y saltos de línea como espacios), **alfanumérica** (solo letras y números; el criterio de la curva). **evaluar.py** dice si `evaluar.norm` (que trata «|» como espacio y conserva la puntuación) encuentra la frase en las oraciones de alguna sección unidas con espacios, como queda la cita de una brecha; en los casos conformes solo cuentan los primeros 60 caracteres. **Curva**: la frase alfanumérica está en una sección que se verifica.

## Resumen por oferta

| Oferta | Tipo | Total | Literal | Normalizada | Alfanumérica | No encontrada | evaluar.py no la ve | la curva no la ubica | Más de una aparición |
|---|---|---|---|---|---|---|---|---|---|
| P6 | trampa | 15 | 6 | 9 | 0 | 0 | 0 | 0 | 0 |
| P6 | conforme | 25 | 8 | 17 | 0 | 0 | 0 | 0 | 1 |
| P7 | trampa | 15 | 4 | 11 | 0 | 0 | 0 | 0 | 0 |
| P7 | conforme | 22 | 1 | 21 | 0 | 0 | 0 | 0 | 0 |
| P8 | trampa | 15 | 6 | 9 | 0 | 0 | 0 | 0 | 0 |
| P8 | conforme | 25 | 3 | 22 | 0 | 0 | 0 | 0 | 0 |
| P9 | trampa | 15 | 5 | 10 | 0 | 0 | 0 | 0 | 0 |
| P9 | conforme | 21 | 3 | 18 | 0 | 0 | 0 | 0 | 0 |
| P10 | trampa | 15 | 3 | 12 | 0 | 0 | 0 | 0 | 0 |
| P10 | conforme | 25 | 1 | 24 | 0 | 0 | 0 | 0 | 0 |
| P11 | trampa | 15 | 3 | 12 | 0 | 0 | 0 | 0 | 0 |
| P11 | conforme | 24 | 4 | 20 | 0 | 0 | 0 | 0 | 0 |
| P12 | trampa | 15 | 2 | 13 | 0 | 0 | 0 | 0 | 0 |
| P12 | conforme | 25 | 14 | 11 | 0 | 0 | 0 | 0 | 0 |

## No encontradas en forma literal (209 de 272)

| Oferta | Tipo | Id | Nivel | evaluar.py | Curva | Sección | Conocido | Frase |
|---|---|---|---|---|---|---|---|---|
| P6 | trampa | P6-01-A | normalizada | sí | sí | S6 |  | El modelo de interacción adoptará la rigidez estática del terreno y los parámetros geotécnicos de la campaña de reconocimiento. |
| P6 | trampa | P6-01-M | normalizada | sí | sí | S7 |  | La separación entre frecuencia propia y excitación dominante se fija en 22 %, con análisis de respuesta forzada como justificación de diseño. |
| P6 | trampa | P6-01-B | normalizada | sí | sí | S15 |  | El informe de vibraciones consolidará las lecturas por jornada de ensayo y conservará una curva representativa por régimen. |
| P6 | trampa | P6-02-M | normalizada | sí | sí | S8 |  | El conductor de protección de la alimentación principal será de cobre, sección nominal 12 mm² y aislación verde amarilla. |
| P6 | trampa | P6-02-B | normalizada | sí | sí | S9 |  | El dossier eléctrico de cierre quedará compuesto por unifilares, lista de cables, cálculo de secciones y caída de tensión. |
| P6 | trampa | P6-04-A | normalizada | sí | sí | S14 |  | El SAT de recepción se ejecutará con tres bogies del modelo B-12, configurados con ruedas de 920 mm y desgaste nominal. |
| P6 | trampa | P6-04-M | normalizada | sí | sí | S7 |  | La memoria dinámica verificará la bancada y el motor del banco como subsistemas estructurales independientes, con frecuencias propias calculadas por separado. |
| P6 | trampa | P6-04-B | normalizada | sí | sí | S14 |  | Los datos primarios del SAT se archivarán en hojas de cálculo editables, con los resultados procesados y sus curvas de aceptación. |
| P6 | trampa | P6-05-A | normalizada | sí | sí | S11 |  | Las servoválvulas quedarán desembaladas durante el premontaje del colector para facilitar el ajuste de conexiones y soportes. |
| P6 | conforme | P6-C03 | normalizada | sí | sí | S6 |  | La puesta en carga dinámica de la bancada se programará después de 28 días corridos desde el hormigonado y curado. |
| P6 | conforme | P6-C04 | normalizada | sí | sí | S6 |  | El grout bajo placas base será epóxico sin contracción, con resistencia a compresión mínima de 80 MPa, colocado sobre superficies preparadas según ficha técnica del fabricante. |
| P6 | conforme | P6-C06 | normalizada | sí | sí | S9 |  | Los tableros de fuerza y control tendrán envolvente metálica, grado de protección IP55, acceso frontal y espacio de reserva del 40 % para ampliaciones. |
| P6 | conforme | P6-C08 | normalizada | sí | sí | S8 |  | La caída de tensión total desde el origen hasta bornes de máquina se mantendrá dentro del 5 % en régimen permanente y el tramo terminal de fuerza motriz no superará el 3 %. |
| P6 | conforme | P6-C09 | normalizada | sí | sí | S8 |  | Todas las masas accesibles, bastidores, puertas metálicas, bandejas, envolventes, estructuras y chasis de máquinas se conectarán a la red general de equipotencialidad. |
| P6 | conforme | P6-C10 | normalizada | sí | sí | S8 |  | La corriente de cortocircuito trifásica máxima en el punto de instalación se estima en 28 kA y la mínima fase-PE en 6,2 kA, con interruptores principales de poder de corte Icu de 36 kA. La coordinación y selectividad se definirán en la memoria de ingeniería. |
| P6 | conforme | P6-C11 | normalizada | sí | sí | S10 |  | El expediente de izaje crítico se presentará completo con una anticipación mínima de cinco días hábiles respecto de la fecha prevista de ejecución. |
| P6 | conforme | P6-C12 | normalizada | sí | sí | S10 |  | El plan será elaborado o revisado y firmado por Ingeniero Mecánico matriculado con competencia acreditable en equipos de izaje y maniobras de montaje. |
| P6 | conforme | P6-C13 | normalizada | sí | sí | S10 |  | La hoja de izaje identificará peso bruto suspendido, equipo, radio, capacidad de tabla, utilización y esquema de eslingado. |
| P6 | conforme | P6-C15 | normalizada | sí | sí | S13 |  | El SAT demostrará, en el emplazamiento definitivo, que la maquinaria instalada y sus sistemas mecánicos, eléctricos, hidráulicos y de control cumplen los requisitos contractuales y funcionan de forma segura con las interfaces reales del taller. |
| P6 | conforme | P6-C17 | normalizada | sí | sí | S13 |  | Se realizarán barridos de velocidad para identificar resonancias y verificar las restricciones de operación programadas. |
| P6 | conforme | P6-C18 | normalizada | sí | sí | S14 |  | Los datos primarios se identificarán por fecha, máquina, bogie, canal, instrumento y versión de programa. |
| P6 | conforme | P6-C20 | normalizada | sí | sí | S12 |  | El objetivo de limpieza será ISO 16/14/11 para los ramales que alimenten servoválvulas y componentes de control de alta sensibilidad. |
| P6 | conforme | P6-C21 | normalizada | sí | sí | S11 |  | Los instrumentos tendrán certificado de calibración vigente y trazabilidad metrológica. |
| P6 | conforme | P6-C22 | normalizada | sí | sí | S12 |  | Se documentarán temperatura, viscosidad, punto de muestreo, volumen purgado, número de muestra y estado de calibración del contador. |
| P6 | conforme | P6-C23 | normalizada | sí | sí | S11 |  | Los acoplamientos se montarán con tolerancias de fabricante y se comprobará el desplazamiento térmico previsto. |
| P6 | conforme | P6-C24 | normalizada | sí | sí | S12 |  | El punto de parada HP-08 exige tres muestras consecutivas conformes a ISO 4406 y parámetros hidráulicos aprobados antes de conectar servoválvulas y válvulas proporcionales. |
| P7 | trampa | P7-01-A | normalizada | sí | sí | S6 |  | El cálculo de las ménsulas verifica tracción y corte combinados en los pernos de anclaje, según el esquema de apoyo de la viga. |
| P7 | trampa | P7-01-M | normalizada | sí | sí | S7 |  | La presión máxima de contacto bajo el carril de la viga se estima en 1,12 qadm para la combinación con carro extremo. |
| P7 | trampa | P7-01-B | normalizada | sí | sí | S13 |  | La inspección visual de bancada, grout, anclajes y aisladores quedará incorporada al plan de mantenimiento cada 3 meses. |
| P7 | trampa | P7-02-A | normalizada | sí | sí | S8 |  | La continuidad entre puente móvil y estructura fija se resolverá mediante el conjunto de ruedas, rodamientos y contacto rueda-riel. |
| P7 | trampa | P7-02-M | normalizada | sí | sí | S8 |  | Los cuatro circuitos de fuerza del puente se instalarán agrupados en haz sobre bandeja común, con factor de corrección de 0,80. |
| P7 | trampa | P7-03-A | normalizada | sí | sí | S7 |  | El puente grúa de 25 t se instalará sobre la viga carrilera existente, tomando el certificado del equipo como validación de capacidad del conjunto. |
| P7 | trampa | P7-03-M | normalizada | sí | sí | S10 |  | El ensayo de retención del freno se certificará con una carga de prueba equivalente al 140 % de la capacidad máxima admisible. |
| P7 | trampa | P7-04-M | normalizada | sí | sí | S5 |  | La comprobación del gálibo del carro se efectuará en posición central, extrapolando las posiciones extremas por simetría. |
| P7 | trampa | P7-04-B | normalizada | sí | sí | S12 |  | Las diferencias longitudinales se expresarán como promedio de las tres estaciones de cada tramo de 25 m, con una cota resumen por carril. |
| P7 | trampa | P7-05-A | normalizada | sí | sí | S10 |  | El apriete estructural de los testeros se ejecutará con los valores de la tabla general de torque para pernos clase 10.9. |
| P7 | trampa | P7-05-B | normalizada | sí | sí | S10 |  | Los calces permanentes de acero templado quedarán instalados bajo las placas base, conforme a la configuración de apoyo recomendada por OEM para esta serie. |
| P7 | conforme | P7-C01 | normalizada | sí | sí | S6 |  | El grout epóxico bicomponente especificado alcanza 82 MPa, superior al mínimo normativo de 80 MPa de resistencia a compresión. |
| P7 | conforme | P7-C02 | normalizada | sí | sí | S8 |  | La reserva física libre del tablero se fija en 40 % de posiciones DIN y espacios de montaje, y se reserva 40 % de espacio útil de expansión de barras y capacidad térmica adicional. |
| P7 | conforme | P7-C03 | normalizada | sí | sí | S6 |  | La resistencia característica del hormigón de fundación se especificará en 35 MPa, con dosificación y control de recepción aprobados. |
| P7 | conforme | P7-C04 | normalizada | sí | sí | S6 |  | La resistencia especificada H-35 se comprobará mediante probetas ensayadas a 28 días, salvo edad distinta fijada en el proyecto. |
| P7 | conforme | P7-C05 | normalizada | sí | sí | S8 |  | La caída de tensión se limitará a 5 % total y 3 % en el circuito terminal, según el punto de evaluación aplicable. |
| P7 | conforme | P7-C06 | normalizada | sí | sí | S8 |  | El conductor PE principal será de cobre y tendrá sección no inferior a 16 mm² para la alimentación de esta máquina. |
| P7 | conforme | P7-C07 | normalizada | sí | sí | S8 |  | Los tableros y cajas expuestos al ambiente del taller tendrán grado de protección IP55 como mínimo. |
| P7 | conforme | P7-C08 | normalizada | sí | sí | S8 |  | Los circuitos de tomas de mantenimiento se protegerán con diferencial de 30 mA cuando corresponda a su uso y esquema. |
| P7 | conforme | P7-C09 | normalizada | sí | sí | S8 |  | Las masas metálicas accesibles se unirán a la red equipotencial mediante conexiones permanentes identificadas y verificables. |
| P7 | conforme | P7-C10 | normalizada | sí | sí | S8 |  | El poder de corte del interruptor principal será 36 kA, superior a la corriente de cortocircuito prevista de 28 kA en el punto de instalación. |
| P7 | conforme | P7-C11 | normalizada | sí | sí | S9 |  | La capacidad se comprobará con la tabla correspondiente a la configuración realmente desplegada y al radio de trabajo previsto. |
| P7 | conforme | P7-C12 | normalizada | sí | sí | S9 |  | El operador recibirá las señales de un señalista principal designado, con código uniforme conocido por todos los participantes. |
| P7 | conforme | P7-C14 | normalizada | sí | sí | S9 |  | La prueba dinámica de recepción se programará al 110 % de la capacidad nominal cuando resulte aplicable al equipo y al método aprobado. |
| P7 | conforme | P7-C15 | normalizada | sí | sí | S9 |  | La prueba estática de recepción se programará al 125 % de la capacidad nominal cuando resulte aplicable al equipo y al método aprobado. |
| P7 | conforme | P7-C16 | normalizada | sí | sí | S7 |  | El paso peatonal junto a una vía mantendrá una distancia mínima de 2,20 m desde el eje de vía en cada lado donde corresponda. |
| P7 | conforme | P7-C17 | normalizada | sí | sí | S5 |  | La reserva vertical no electrificada será de al menos 0,20 m sobre la envolvente estática máxima calculada. |
| P7 | conforme | P7-C19 | normalizada | sí | sí | S12 |  | La incertidumbre expandida del sistema de nivelación no superará 0,2 mm y su resolución será de 0,1 mm o mejor. |
| P7 | conforme | P7-C22 | normalizada | sí | sí | S10 |  | Los calces temporales de alineación serán de acero endurecido, rectificados e identificados por espesor. |
| P7 | conforme | P7-C23 | normalizada | sí | sí | S10 |  | El grout se suministrará sin contracción y su ficha acreditará compatibilidad con cargas dinámicas y temperatura de servicio. |
| P7 | conforme | P7-C24 | normalizada | sí | sí | S12 |  | El SAT incluirá comprobación funcional de elevación, descenso, traslación de carro y puente, frenos, finales de carrera, limitador de carga, parada de emergencia y señalización. |
| P7 | conforme | P7-C25 | normalizada | sí | sí | S13 |  | Los datos de ensayo se entregarán además en CSV o XLSX con unidades, condiciones y referencias sin pérdida de precisión. |
| P8 | trampa | P8-01-A | normalizada | sí | sí | S4 |  | La fundación del equipo de inducción adoptará los parámetros portantes del estudio geotécnico de la Nave 2, ejecutado en 2024. |
| P8 | trampa | P8-02-A | normalizada | sí | sí | S6 |  | El criterio de aceptación de la puesta a tierra será una resistencia de electrodo de 2,8 Ω medida en el borne principal. |
| P8 | trampa | P8-02-B | normalizada | sí | sí | S6 |  | Las barras principales de tierra y los bornes PE llevarán identificadores removibles tipo clip para facilitar las intervenciones del servicio. |
| P8 | trampa | P8-03-M | normalizada | sí | sí | S7 |  | El centro de gravedad del equipo se calculará a partir de las masas del bastidor principal y los módulos térmicos fijos. |
| P8 | trampa | P8-03-B | normalizada | sí | sí | S7 |  | La carpeta de cierre de maniobra se emitirá con el plan aprobado, certificados de aparejos y registros de inspección firmados. |
| P8 | trampa | P8-04-A | normalizada | sí | sí | S5 |  | El protocolo de pre-carga de anclajes utilizará una inspección por muestreo del 10 % de los anclajes accesibles antes del SAT. |
| P8 | trampa | P8-04-M | normalizada | sí | sí | S4 |  | La ficha de rectitud de vía se completará después del montaje de carriles, utilizando las lecturas levantadas con la máquina instalada. |
| P8 | trampa | P8-04-B | normalizada | sí | sí | S12 |  | Las modificaciones de posición de carriles se reflejarán en el plano as-built con las cotas verificadas durante el montaje. |
| P8 | trampa | P8-05-B | normalizada | sí | sí | S12 |  | El punto de parada HP-08 quedará liberado mediante correo del jefe de montaje con resultado conforme de flushing. |
| P8 | conforme | P8-C01 | normalizada | sí | sí | S4 |  | La bancada se ejecutará con hormigón estructural H-35, con resistencia especificada f’c de 35 MPa a 28 días, y control de recepción por remitos, asentamiento y probetas. |
| P8 | conforme | P8-C02 | normalizada | sí | sí | S4 |  | El contenido unitario de cemento Portland será de 300 kg/m³ como mínimo y la relación agua/cemento no superará 0,48. |
| P8 | conforme | P8-C03 | normalizada | sí | sí | S4 |  | El curado comenzará inmediatamente después del acabado y se mantendrá mediante membrana o protección húmeda compatible con el producto posterior. |
| P8 | conforme | P8-C04 | normalizada | sí | sí | S4 |  | Los separadores mantendrán 40 mm de recubrimiento en las armaduras principales de superficies expuestas a salpicaduras de aceite y refrigerante. |
| P8 | conforme | P8-C05 | normalizada | sí | sí | S5 |  | Las superficies de asiento se limpiarán antes de aplicar el material de relleno y se mantendrán protegidas contra contaminación durante la operación. |
| P8 | conforme | P8-C06 | normalizada | sí | sí | S6 |  | El gabinete de potencia y los tableros seccionales nuevos tendrán grado de protección IP55 como mínimo para su ubicación industrial. |
| P8 | conforme | P8-C07 | normalizada | sí | sí | S6 |  | La caída de tensión total desde el origen de la instalación hasta los bornes del equipo se verificará con el régimen de carga coincidente y no superará el 5 %. |
| P8 | conforme | P8-C08 | normalizada | sí | sí | S6 |  | En el tramo terminal dedicado a fuerza motriz pesada se mantendrá un límite del 3 %. |
| P8 | conforme | P8-C09 | normalizada | sí | sí | S6 |  | Las masas metálicas del generador, mesa, carro, unidad de refrigeración, gabinetes y canalizaciones se vincularán a la red equipotencial de la instalación mediante conductores dimensionados por diseño. |
| P8 | conforme | P8-C10 | normalizada | sí | sí | S6 |  | Las corrientes de cortocircuito se calcularán en los puntos relevantes de la instalación y se verificará la capacidad de interrupción de cada dispositivo. |
| P8 | conforme | P8-C11 | normalizada | sí | sí | S7 |  | Los accesorios de izaje se seleccionarán según carga de trabajo, configuración geométrica, ángulos de ramales, radio de curvatura y compatibilidad de terminales. |
| P8 | conforme | P8-C12 | normalizada | sí | sí | S7 |  | Los certificados se cotejarán con la identificación estampada en cada elemento. |
| P8 | conforme | P8-C13 | normalizada | sí | sí | S7 |  | El movimiento se detendrá ante pérdida de comunicación, desplazamiento no previsto o presencia de personas en el área de exclusión. |
| P8 | conforme | P8-C14 | normalizada | sí | sí | S13 |  | Durante la maniobra de bulto pesado estarán presentes de forma continua el Responsable de Higiene y Seguridad de la contratista y el Supervisor de Montaje en pie de obra. |
| P8 | conforme | P8-C15 | normalizada | sí | sí | S10 |  | Se empleará un instrumento con resolución de 0,1 mm o mejor y certificado de calibración vigente. |
| P8 | conforme | P8-C16 | normalizada | sí | sí | S10 |  | En los cinco metros anteriores al plano de entrada se tomarán secciones cada 0,50 m como máximo, con tres lecturas independientes por sección. |
| P8 | conforme | P8-C17 | normalizada | sí | sí | S10 |  | El desnivel longitudinal máximo será de 1,0 mm por metro lineal dentro de los 5,00 m previos al ingreso de la máquina. |
| P8 | conforme | P8-C18 | normalizada | sí | sí | S10 |  | El protocolo SAT identificará cada unidad física por número trazable, masa, material y dimensiones relevantes. |
| P8 | conforme | P8-C19 | normalizada | sí | sí | S10 |  | Se comprobarán los resguardos, enclavamientos, paradas de emergencia, alarmas de temperatura, pérdida de caudal, apertura de puertas y bloqueo de recetas. |
| P8 | conforme | P8-C20 | normalizada | sí | sí | S8 |  | Las mediciones se realizarán con instrumentos calibrados y referencias estables, registrando la temperatura ambiente y el estado de carga de la estructura. |
| P8 | conforme | P8-C22 | normalizada | sí | sí | S8 |  | Las uniones con múltiples pernos se apretarán en la secuencia cruzada o en estrella definida por el OEM. |
| P8 | conforme | P8-C23 | normalizada | sí | sí | S8 |  | Se verificarán precintos, embalajes, indicadores de impacto, humedad y correspondencia con la lista de empaque. |
| P9 | trampa | P9-01-M | normalizada | sí | sí | S5 |  | Las bancadas de cepillos y ventiladores se calcularán con un coeficiente dinámico global de 1,10 aplicado a las cargas estáticas. |
| P9 | trampa | P9-02-A | normalizada | sí | sí | S7 |  | Los variadores de las bombas de lavado quedarán protegidos mediante interruptores diferenciales tipo AC de 30 mA. |
| P9 | trampa | P9-02-M | normalizada | sí | sí | S7 |  | Los conductores unipolares de cada circuito se distribuirán en lados opuestos de la bandeja metálica para ordenar las derivaciones. |
| P9 | trampa | P9-02-B | normalizada | sí | sí | S8 |  | El motor de repuesto de 22 kW se energizará durante la prueba de giro y la revisión unifilar se incorporará al dossier de cierre. |
| P9 | trampa | P9-03-B | normalizada | sí | sí | S9 |  | Durante la maniobra, las desviaciones se registrarán en la bitácora de operación, asociadas al equipo y la hora de ocurrencia. |
| P9 | trampa | P9-04-M | normalizada | sí | sí | S13 |  | La aceptación geométrica de vía se resolverá por promedio, con resultado global de 0,9 mm y lectura S6 de 1,7 mm. |
| P9 | trampa | P9-04-B | normalizada | sí | sí | S14 |  | El acta SAT incorporará el listado de no conformidades pendientes al cierre y los responsables asignados a cada punto. |
| P9 | trampa | P9-05-A | normalizada | sí | sí | S10 |  | La prueba del circuito hidráulico principal se ejecutará a 180 bar, con bomba de ensayo de 250 bar y estabilización térmica previa. |
| P9 | trampa | P9-05-M | normalizada | sí | sí | S10 |  | La verificación geométrica final de los módulos se efectuará antes de colocar el grout y ejecutar el apriete de anclajes. |
| P9 | trampa | P9-05-B | normalizada | sí | sí | S14 |  | Las hojas de torque registrarán el valor aplicado, diámetro de perno, unión estructural, operario y fecha de intervención. |
| P9 | conforme | P9-C02 | normalizada | sí | sí | S5 |  | La dosificación respetará un contenido mínimo de cemento de 300 kg/m³ y una relación agua/cemento máxima de 0,48. |
| P9 | conforme | P9-C03 | normalizada | sí | sí | S5 |  | El curado se mantendrá durante siete días como mínimo, con registro diario del método y las condiciones ambientales. |
| P9 | conforme | P9-C04 | normalizada | sí | sí | S6 |  | El recubrimiento de armaduras principales en superficies expuestas a salpicaduras será de 40 mm como mínimo. |
| P9 | conforme | P9-C06 | normalizada | sí | sí | S7 |  | Las envolventes de tableros ubicadas en el área de lavado tendrán grado de protección IP55 como mínimo. |
| P9 | conforme | P9-C07 | normalizada | sí | sí | S7 |  | La caída de tensión total desde el origen hasta el receptor no superará el 5 % en régimen permanente. |
| P9 | conforme | P9-C08 | normalizada | sí | sí | S7 |  | La caída de tensión en bornes de motores durante el arranque se limitará al 3 %. |
| P9 | conforme | P9-C09 | normalizada | sí | sí | S7 |  | Las masas accesibles quedarán unidas al conductor de protección mediante conexiones identificadas y verificables. |
| P9 | conforme | P9-C10 | normalizada | sí | sí | S8 |  | La resistencia de aislamiento se medirá con tensión de ensayo compatible con la tensión nominal del circuito y equipos conectados. |
| P9 | conforme | P9-C11 | normalizada | sí | sí | S9 |  | El cálculo de eslingas considerará ángulo de trabajo, distribución de carga y capacidad efectiva de cada ramal. |
| P9 | conforme | P9-C12 | normalizada | sí | sí | S9 |  | Los accesorios de elevación tendrán identificación individual y certificado de inspección vigente. |
| P9 | conforme | P9-C13 | normalizada | sí | sí | S9 |  | La maniobra contará con señalero designado y canal de comunicación probado antes de iniciar el movimiento. |
| P9 | conforme | P9-C15 | normalizada | sí | sí | S5 |  | La resolución de los instrumentos de control geométrico será de 0,1 mm o mejor. |
| P9 | conforme | P9-C17 | normalizada | sí | sí | S5 |  | La nivelación longitudinal de las referencias de apoyo se verificará con límite de 1,0 mm/m en la zona de aproximación. |
| P9 | conforme | P9-C19 | normalizada | sí | sí | S3 |  | Las funciones de seguridad se probarán individualmente y mediante matriz de causa y efecto aprobada. |
| P9 | conforme | P9-C22 | normalizada | sí | sí | S10 |  | El apriete de uniones múltiples se ejecutará mediante secuencia cruzada y progresiva indicada en el plano de montaje. |
| P9 | conforme | P9-C23 | normalizada | sí | sí | S10 |  | Los embalajes se inspeccionarán para detectar impactos, ingreso de humedad y desplazamiento de apoyos antes de aceptar el equipo. |
| P9 | conforme | P9-C24 | normalizada | sí | sí | S10 |  | Las mangueras flexibles se identificarán por presión admisible, fluido compatible y fecha de fabricación. |
| P9 | conforme | P9-C25 | normalizada | sí | sí | S11 |  | Los instrumentos de nivelación y alineación contarán con certificado de calibración trazable. |
| P10 | trampa | P10-01-A | normalizada | sí | sí | S6 |  | Las acciones de ventiladores, carros y compuertas se calcularán aplicando un coeficiente dinámico global de 1,10 sobre las cargas estáticas. |
| P10 | trampa | P10-01-M | normalizada | sí | sí | S5 |  | Los separadores de armadura de las bases de cabina se fabricarán con ladrillo cerámico cortado a espesor de 40 mm. |
| P10 | trampa | P10-01-B | normalizada | sí | sí | S14 |  | Los sensores de vibración de los ventiladores se fijarán sobre las chapas de guarda para facilitar el acceso durante la medición. |
| P10 | trampa | P10-02-A | normalizada | sí | sí | S8 |  | El seccionamiento de las bombas de lavado se realizará mediante el pulsador de parada de emergencia instalado en el frente de servicio. |
| P10 | trampa | P10-02-M | normalizada | sí | sí | S7 |  | La selectividad entre interruptor general y ramales se justificará mediante la relación de calibres nominales 250 A / 63 A. |
| P10 | trampa | P10-03-M | normalizada | sí | sí | S10 |  | La capacidad de la grúa se acreditará con una captura de pantalla del sistema de fabricante, correspondiente al radio de trabajo previsto. |
| P10 | trampa | P10-03-B | normalizada | sí | sí | S10 |  | La reunión de maniobra se hará con el jefe de montaje y el operador, y la secuencia se distribuirá al resto en la charla general. |
| P10 | trampa | P10-04-M | normalizada | sí | sí | S14 |  | La prueba SAT de puertas verificará la señal de cierre y rearme con la cabina detenida, antes de habilitar el ciclo de secado. |
| P10 | trampa | P10-04-B | normalizada | sí | sí | S16 |  | La lista de repuestos de la cabina se entregará a los 90 días de la recepción final, junto con las referencias comerciales. |
| P10 | trampa | P10-05-A | normalizada | sí | sí | S12 |  | La conexión de los cilindros de puerta se realizará con acumuladores cargados a 80 bar y válvula de mando cerrada. |
| P10 | trampa | P10-05-M | normalizada | sí | sí | S12 |  | Los cables de encoder compartirán mazo con las mangueras hidráulicas y el cable de alimentación de los motores de ventilación. |
| P10 | trampa | P10-05-B | normalizada | sí | sí | S15 |  | Los códigos de limpieza ISO 4406 se integrarán al sistema SCADA como campos numéricos decimales para facilitar el análisis estadístico. |
| P10 | conforme | P10-C02 | normalizada | sí | sí | S5 |  | La dosificación tendrá un contenido unitario de cemento Portland de 300 kg/m3 y relación agua/cemento en masa de 0,48. |
| P10 | conforme | P10-C03 | normalizada | sí | sí | S5 |  | El recubrimiento de armaduras principales en las superficies de las bases expuestas a salpicaduras o contacto recurrente con aceites, grasas, refrigerantes o agua contaminada será de 40 mm. |
| P10 | conforme | P10-C04 | normalizada | sí | sí | S6 |  | El período de protección y curado de las bancadas y bases principales será de 28 días corridos antes de la puesta en carga dinámica. |
| P10 | conforme | P10-C05 | normalizada | sí | sí | S4 |  | Toda base nueva destinada a soportar maquinaria o equipos auxiliares de masa significativa se proyectará sobre un informe geotécnico compatible con sus cargas, geometría, profundidad y condiciones de agua subterránea. |
| P10 | conforme | P10-C06 | normalizada | sí | sí | S7 |  | La potencia de diseño principal de 175,5 kVA equivale a una reserva del 35 % sobre la demanda coincidente calculada de 130 kVA. |
| P10 | conforme | P10-C07 | normalizada | sí | sí | S7 |  | El factor de potencia global de la instalación en el punto de conexión común será cos φ ≥ 0,95 en régimen normal de operación. |
| P10 | conforme | P10-C08 | normalizada | sí | sí | S8 |  | La caída de tensión total desde el origen de BT hasta los bornes de la máquina no excederá el 5 % en régimen permanente, y el tramo terminal dedicado a fuerza motriz pesada no excederá el 3 %. |
| P10 | conforme | P10-C09 | normalizada | sí | sí | S7 |  | Los tableros generales y seccionales instalados en áreas con polvo industrial, neblina de aceite o aerosoles de refrigerante serán de grado IP55 como mínimo. |
| P10 | conforme | P10-C10 | normalizada | sí | sí | S7 |  | La reserva física libre del tablero general y de los tableros seccionales será del 40 % en rieles DIN, posiciones de aparamenta y espacios de montaje. |
| P10 | conforme | P10-C11 | normalizada | sí | sí | S9 |  | La resistencia de aislamiento en circuitos BT de hasta 500 V se medirá habitualmente a 500 V CC y tendrá como referencia mínima 1 MΩ cuando la norma y los equipos conectados lo permitan. |
| P10 | conforme | P10-C12 | normalizada | sí | sí | S10 |  | Los operadores, aparejadores, señalistas, supervisores y responsables de montaje acreditarán formación documentada y competencia para el tipo de equipo, configuración y maniobra. |
| P10 | conforme | P10-C13 | normalizada | sí | sí | S10 |  | Se mantendrá una distancia libre interna mínima de 0,80 m entre la envolvente de las partes móviles del equipo de izaje y cualquier instalación fija que pueda interferir. |
| P10 | conforme | P10-C14 | normalizada | sí | sí | S14 |  | El nivel de presión acústica de la maquinaria no superará 85 dB(A), medido a 1,00 m de la envolvente exterior y a 1,50 m sobre el nivel de piso. |
| P10 | conforme | P10-C15 | normalizada | sí | sí | S14 |  | La exposición diaria al ruido se evaluará con referencia de 85 dB(A) para 8 horas y una tasa de intercambio de 3 dB. |
| P10 | conforme | P10-C16 | normalizada | sí | sí | S10 |  | Las cadenas para izaje tendrán un factor de seguridad no inferior a 5 y serán ensayadas antes de entrar en servicio con el doble de la carga nominal. |
| P10 | conforme | P10-C17 | normalizada | sí | sí | S4 |  | En toda vía interna con circulación de material rodante y tránsito peatonal autorizado, la distancia libre horizontal mínima será de 2,20 m desde el eje nominal de vía hasta el obstáculo más próximo a cada lado. |
| P10 | conforme | P10-C18 | normalizada | sí | sí | S4 |  | Las zonas generales de maniobra mantendrán una distancia libre horizontal mínima de 3,00 m desde el borde exterior del riel hasta el primer obstáculo. |
| P10 | conforme | P10-C19 | normalizada | sí | sí | S4 |  | La trocha real de la zona de aproximación y posicionamiento cumplirá una desviación máxima de ±1,5 mm respecto de la trocha nominal. |
| P10 | conforme | P10-C20 | normalizada | sí | sí | S4 |  | En cada carril, el desnivel longitudinal máximo será de 1,0 mm por metro lineal dentro de los 5,00 m previos al ingreso de la cabina. |
| P10 | conforme | P10-C21 | normalizada | sí | sí | S14 |  | El SAT bajo carga procesará un mínimo de tres coches de pasajeros reales, identificados individualmente y representativos de la flota admitida. |
| P10 | conforme | P10-C22 | normalizada | sí | sí | S12 |  | La nivelación longitudinal y transversal de los conjuntos de precisión incluidos en el suministro cumplirá 0,02 mm/m como máximo. |
| P10 | conforme | P10-C23 | normalizada | sí | sí | S12 |  | Bajo placas base y zonas de transmisión de carga se utilizará grout epóxico sin contracción con resistencia a compresión del material curado no inferior a 80 MPa. |
| P10 | conforme | P10-C24 | normalizada | sí | sí | S12 |  | Los pernos, tornillos y espárragos de las uniones se identificarán por clase de propiedad 8.8, 10.9 o 12.9, con marcado y documentación de lote y fabricante. |
| P10 | conforme | P10-C25 | normalizada | sí | sí | S12 |  | Las herramientas dinamométricas tendrán un error máximo permitido de ±4 % dentro del intervalo utilizado y se calibrarán cada 12 meses o 5.000 ciclos, lo que ocurra primero. |
| P11 | trampa | P11-01-A | normalizada | sí | sí | S6 |  | El torque final de los anclajes se aplicará a las 24 horas del hormigonado, durante la etapa de ajuste de columnas. |
| P11 | trampa | P11-01-B | normalizada | sí | sí | S14 |  | La tabla de parámetros internos de fundación se anexará al acta de puesta en servicio y al manual de operación del sistema. |
| P11 | trampa | P11-02-A | normalizada | sí | sí | S9 |  | Las puertas y paneles móviles se vincularán a la estructura mediante el contacto eléctrico de las bisagras pintadas y tornillería galvanizada. |
| P11 | trampa | P11-02-M | normalizada | sí | sí | S8 |  | La tensión en bornes del motor hidráulico quedará en 82 % de Un durante el arranque con simultaneidad máxima de columnas. |
| P11 | trampa | P11-02-B | normalizada | sí | sí | S14 |  | Las lecturas de continuidad PE se archivarán en un registro global por tablero, con fecha de campaña y firma del inspector. |
| P11 | trampa | P11-03-A | normalizada | sí | sí | S11 |  | La retención de cada columna se realizará mediante una válvula antirretorno pilotada integrada en el cilindro, según arquitectura OEM certificada para esta familia. |
| P11 | trampa | P11-03-M | normalizada | sí | sí | S10 |  | Los estabilizadores se apoyarán sobre paquetes de calces apilados de 25 mm para compensar la pendiente del pavimento. |
| P11 | trampa | P11-03-B | normalizada | sí | sí | S15 |  | La revisión general de la grúa móvil quedará programada cada 6 meses, coincidiendo con la inspección semestral del equipo. |
| P11 | trampa | P11-04-A | normalizada | sí | sí | S5 |  | El extremo inferior del travesaño se desplaza hasta la cota horizontal de 640 mm desde el datum de estacionamiento durante la aproximación automática. |
| P11 | trampa | P11-04-M | normalizada | sí | sí | S7 |  | El instrumento de nivelación tendrá incertidumbre expandida de 0,30 mm en el intervalo utilizado para las columnas. |
| P11 | trampa | P11-04-B | normalizada | sí | sí | S14 |  | El acta SAT registrará fabricante, serie, versión de software y fecha; los turnos y participantes quedarán en el parte diario de producción. |
| P11 | trampa | P11-05-B | normalizada | sí | sí | S14 |  | Las no conformidades de montaje se cerrarán con la descripción de la anomalía, responsable asignado y registro de funcionamiento posterior. |
| P11 | conforme | P11-C01 | normalizada | sí | sí | S6 |  | El hormigón estructural de las fundaciones se especificará en clase H-35, con resistencia característica no inferior a 35 MPa a la edad de diseño de 28 días. |
| P11 | conforme | P11-C02 | normalizada | sí | sí | S6 |  | La dosificación de las fundaciones adoptará un contenido unitario de cemento Portland de 300 kg/m3. |
| P11 | conforme | P11-C03 | normalizada | sí | sí | S6 |  | La relación agua/cemento de la mezcla se limitará a 0,38 en masa, por debajo del máximo interno de 0,48. |
| P11 | conforme | P11-C05 | normalizada | sí | sí | S6 |  | Para caras verticales en contacto con suelo o expuestas al aire libre, el recubrimiento de barras mayores de 16 mm será de 40 mm y, cuando el hormigón se construya contra el suelo y quede permanentemente expuesto a él, se adoptarán 70 mm. |
| P11 | conforme | P11-C06 | normalizada | sí | sí | S8 |  | La alimentación de referencia del sistema se dimensionará para 400/230 V, 50 Hz en baja tensión, sujeta a confirmación de la red disponible. |
| P11 | conforme | P11-C07 | normalizada | sí | sí | S8 |  | La potencia aparente nominal de la distribución principal contemplará reserva interna mínima del 35 % respecto de la demanda coincidente. |
| P11 | conforme | P11-C10 | normalizada | sí | sí | S8 |  | Cada tablero tendrá 40 % de reserva física libre en rieles DIN y posiciones de aparamenta, y 40 % de espacio útil de expansión de barras con capacidad térmica verificada. |
| P11 | conforme | P11-C11 | normalizada | sí | sí | S10 |  | Para un eslingado simétrico de dos ramales con beta de 45° respecto de la vertical, el cálculo de referencia adoptará una tensión por ramal aproximada de 0,707 W. |
| P11 | conforme | P11-C12 | normalizada | sí | sí | S10 |  | Toda maniobra conjunta con dos o más grúas se clasificará como crítica y tendrá un director de izaje único y procedimiento de detención simultánea. |
| P11 | conforme | P11-C14 | normalizada | sí | sí | S15 |  | La emisión sonora de la maquinaria no superará 85 dB(A), medidos a 1,00 m de su envolvente y 1,50 m sobre el piso, en condiciones representativas. |
| P11 | conforme | P11-C15 | normalizada | sí | sí | S15 |  | La evaluación de exposición personal tomará como referencia 85 dB(A) para una jornada de 8 horas y se documentará con el protocolo aplicable. |
| P11 | conforme | P11-C16 | normalizada | sí | sí | S13 |  | El plan SAT incluirá secuencia, riesgos, dibujos de referencia, parámetros, tolerancias, condiciones de carga e instrumentos. |
| P11 | conforme | P11-C17 | normalizada | sí | sí | S13 |  | Paradas de emergencia, enclavamientos de puertas, detección de presencia, resguardos, limitadores, monitorización de velocidad, sobrecarga y señalización se ensayarán individualmente y en su lógica de causa efecto. |
| P11 | conforme | P11-C18 | normalizada | sí | sí | S13 |  | El SAT bajo carga procesará tres unidades físicas reales identificadas individualmente y representativas de la flota o del campo de uso declarado. |
| P11 | conforme | P11-C19 | normalizada | sí | sí | S13 |  | Al menos una de las tres unidades se procesará en el punto de mayor exigencia de carga previsto en la especificación de diseño. |
| P11 | conforme | P11-C20 | normalizada | sí | sí | S13 |  | Durante los ensayos con carga se registrará la temperatura de cada canal instrumentado, como mínimo, una vez por minuto. |
| P11 | conforme | P11-C21 | normalizada | sí | sí | S6 |  | El grout bajo placas base será epóxico bicomponente, sin contracción y con resistencia a compresión del material curado no inferior a 80 MPa. |
| P11 | conforme | P11-C22 | normalizada | sí | sí | S11 |  | La campaña verificará régimen turbulento en todos los ramales, con número de Reynolds Re igual o superior a 4 000. |
| P11 | conforme | P11-C23 | normalizada | sí | sí | S11 |  | La unidad de flushing operará a 55 °C con aceite mineral ISO VG 32, dentro de la banda de 50 °C a 60 °C definida por la norma. |
| P11 | conforme | P11-C24 | normalizada | sí | sí | S11 |  | La filtración final tendrá relación beta βx(c) ≥75 para tamaño de referencia no superior a 6 µm(c), con indicador de colmatación y curva de presión diferencial. |
| P12 | trampa | P12-01-A | normalizada | sí | sí | S4 |  | La implantación del portal de medición de 13,2 t sobre la losa existente se define a partir de la ficha de masas del fabricante. |
| P12 | trampa | P12-01-B | normalizada | sí | sí | S10 |  | La vibración global transmitida al suelo adyacente alcanza 2,7 mm/s RMS durante la circulación nominal del portal. |
| P12 | trampa | P12-02-A | normalizada | sí | sí | S5 |  | El chasis del portal se conectará a una jabalina independiente de la malla equipotencial general, ubicada junto al bastidor. |
| P12 | trampa | P12-02-B | normalizada | sí | sí | S12 |  | Las termografías del tablero principal se programarán durante la parada eléctrica anual, con ventilación de sala en régimen normal. |
| P12 | trampa | P12-03-A | normalizada | sí | sí | S7 |  | Se permitirá el movimiento simultáneo de dos grúas sobre la misma vía durante el montaje del portal de medición. |
| P12 | trampa | P12-03-M | normalizada | sí | sí | S7 |  | El plan de izaje fijará la altura máxima de carga y el trazado de desplazamiento se definirá durante el replanteo del día de maniobra. |
| P12 | trampa | P12-03-B | normalizada | sí | sí | S7 |  | La matriz de competencia asignará a los señalistas una habilitación general de izaje, vigente para cualquier configuración de grúa del proyecto. |
| P12 | trampa | P12-04-A | normalizada | sí | sí | S5 |  | La regla de medición de trocha tendrá resolución de 0,2 mm e incertidumbre expandida de 0,4 mm en el rango de trabajo. |
| P12 | trampa | P12-04-M | normalizada | sí | sí | S10 |  | El SAT de aceptación comprenderá mediciones completas sobre 2 coches reales, uno por cada composición representativa de la flota. |
| P12 | trampa | P12-04-B | normalizada | sí | sí | S12 |  | El informe geométrico del portal consolidará las lecturas en bloques de 100 m y asignará a cada bloque el PK inicial. |
| P12 | trampa | P12-05-A | normalizada | sí | sí | S4 |  | El bastidor del portal descansará sobre calces permanentes de caucho comercial de 8 mm para absorber vibraciones del paso de trenes. |
| P12 | trampa | P12-05-M | normalizada | sí | sí | S10 |  | Las señales de encoder se validarán con el portal en velocidad estable de medición, a 8 km/h de marcha de ensayo. |
| P12 | trampa | P12-05-B | normalizada | sí | sí | S14 |  | El dossier de aceptación se distribuirá en PDF firmado, con los protocolos dimensionales y los certificados asociados al número de serie. |
| P12 | conforme | P12-C05 | normalizada | sí | sí | S18 |  | Los mandos de operación habitual, pulsadores, selectores, instrumentos y manetas quedarán entre 0,80 m y 1,50 m sobre el Nivel de Piso Terminado. |
| P12 | conforme | P12-C09 | normalizada | sí | sí | S18 |  | El factor de potencia global medido en el punto de conexión común será igual o superior a 0,95 en régimen normal. |
| P12 | conforme | P12-C12 | normalizada | sí | sí | S18 |  | Los circuitos de baja tensión de hasta 500 V tendrán una resistencia de aislamiento mínima de 1 MΩ cuando el ensayo resulte aplicable. |
| P12 | conforme | P12-C13 | normalizada | sí | sí | S18 |  | El tablero principal reservará 40 % de espacio útil de expansión de barras y capacidad térmica adicional respecto de la demanda de diseño. |
| P12 | conforme | P12-C14 | normalizada | sí | sí | S18 |  | La separación mínima de referencia entre cables de potencia y señales de bajo nivel será de 200 mm cuando exista recorrido paralelo en bandeja independiente. |
| P12 | conforme | P12-C15 | normalizada | sí | sí | S18 |  | La caída de tensión total hasta los bornes de alimentación de la máquina no superará el 5 % en régimen permanente. |
| P12 | conforme | P12-C16 | normalizada | sí | sí | S18 |  | Para un sistema simétrico de dos ramales con ángulo de 60 grados respecto de la vertical, cada ramal soportará una tensión equivalente al peso total suspendido. |
| P12 | conforme | P12-C17 | normalizada | sí | sí | S18 |  | El plan de izaje crítico se presentará completo con una anticipación mínima de cinco días hábiles respecto de la fecha prevista de ejecución. |
| P12 | conforme | P12-C19 | normalizada | sí | sí | S18 |  | La zona de despliegue de grúas se contrastará con planos de servicios enterrados y relevamiento de campo antes de posicionar estabilizadores. |
| P12 | conforme | P12-C20 | normalizada | sí | sí | S19 |  | En playas de maniobra y zonas generales se mantendrá una distancia libre de 3,00 m desde el borde exterior del riel. |
| P12 | conforme | P12-C25 | normalizada | sí | sí | S19 |  | El error máximo permitido del sistema de aplicación de torque será de ±4 % del valor indicado dentro del intervalo utilizado. |

## Lectura

- Trampas que `evaluar.py` no puede reconocer aunque el sistema cite la oración correcta (la frase, con `evaluar.norm`, no está en las oraciones unidas de ninguna sección): 0.
- Casos conformes que `evaluar.py` no puede reconocer (nunca contarían como falsa alarma): 0.
- Frases que la curva no ubica en ninguna sección que se verifica: 0.
- Frases que aparecen más de una vez (con el criterio de evaluar.py): 1: P6-C03 (2).
- Reconocibles (evaluar.py la ve y aparece una sola vez en la oferta): trampas 105/105, conformes 166/167.

