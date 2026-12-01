# Fase 2. Comprensión de los datos

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Análisis: 30/11/2026.

## 1. Recolección de los datos iniciales

Para estudiar los nacidos vivos registrados utilizamos el corte del Certificado de Nacido Vivo (CNV) correspondiente al 31 de mayo de 2026, publicado por el Ministerio de Salud en la Plataforma Nacional de Datos Abiertos. Trabajamos con la copia disponible de ese corte y la contrastamos con el diccionario oficial. Así mantenemos la misma fuente y delimitación temporal definidas en la comprensión del negocio. [1, 2]

| Elemento | Descripción |
| --- | --- |
| Fuente principal | Registros de nacidos vivos del CNV, MINSA. |
| Recurso utilizado | DATOS_ABIERTOS_CNV_31052026.CSV. |
| Unidad de registro | Una fila de nacido vivo registrado; no equivale a un parto ni identifica por sí sola a una persona única. |
| Unidad de interés | Conteo mensual por departamento de domicilio materno. |
| Estructura | CSV con separador punto y coma, codificación UTF-8 y 22 campos. |
| Documentación | Diccionario oficial del CNV y guía CRISP-DM del curso. |

### Cómo realizamos la revisión

Aplicamos un perfilado completo de datos (data profiling): recorrimos todos los registros, contamos los valores de cada variable y resumimos su estructura, cobertura y calidad. Elegimos una lectura secuencial porque permite revisar más de cinco millones de filas sin cargar toda la tabla individual en memoria. Utilizamos Python y contadores de frecuencias; no trabajamos con una muestra.

| Tarea de la fase | Método que aplicamos | Resultado |
| --- | --- | --- |
| Recolectar | Inventario de la fuente, revisión del corte y comprobación de integridad mediante SHA-256. | Origen, versión y características de acceso. |
| Describir | Perfilado de estructura, frecuencias y documentación semántica. | Descripción, volumen y diccionario de 22 variables. |
| Explorar | Análisis exploratorio de datos (EDA), gráficos y estadística descriptiva. | Patrones temporales, distribución territorial y alertas. |
| Verificar calidad | Perfilado basado en reglas explícitas de completitud, formato, estructura y cobertura. | Indicadores por variable y diagnóstico de incidencias. |

La fase se concentra en conocer y evaluar la fuente. Los conteos que utilizamos en los gráficos son resúmenes exploratorios. No exportamos un conjunto individual depurado ni ajustamos modelos predictivos. [3]

## 2. Descripción de los datos y determinación del volumen

La fuente contiene información temporal del nacimiento, características del recién nacido y de la madre, antecedentes, domicilio y datos de atención. Identificamos 25 ámbitos territoriales: los 24 departamentos y Callao. El ubigeo corresponde al domicilio materno; la IPRESS identifica el establecimiento donde se registró el certificado. [2]

| Medida | Resultado | Cómo la obtuvimos |
| --- | --- | --- |
| Registros | 5 065 065 | Contamos las filas de datos; excluimos únicamente la cabecera del conteo. |
| Variables | 22 | Contrastamos la cabecera real con el diccionario por nombre de campo. |
| Volumen físico | 857,24 MB | Dividimos los 857 244 174 bytes entre 1 000 000. |
| Celdas lógicas | 111 431 430 | Multiplicamos registros por variables: N × 22. |
| Cobertura temporal | 137 meses | De enero de 2015 a mayo de 2026. |
| Domicilio identificado | 5 055 884 | Registros con seis dígitos y prefijo territorial reconocido. |
| Domicilio desconocido | 9 181 | Registros con el código -1; se describen por separado. |

### Distribución anual

| Año | Registros | Meses observados | Variación anual (%) |
| --- | --- | --- | --- |
| 2015 | 417 414 | 12 | — |
| 2016 | 459 738 | 12 | 10,14 |
| 2017 | 480 488 | 12 | 4,51 |
| 2018 | 494 035 | 12 | 2,82 |
| 2019 | 485 271 | 12 | -1,77 |
| 2020 | 461 754 | 12 | -4,85 |
| 2021 | 462 658 | 12 | 0,20 |
| 2022 | 466 046 | 12 | 0,73 |
| 2023 | 410 495 | 12 | -11,92 |
| 2024 | 390 092 | 12 | -4,97 |
| 2025 | 376 837 | 12 | -3,40 |
| 2026 | 160 237 | 5 | — |

Calculamos la variación anual como 100 × (N del año actual − N del año anterior) / N del año anterior. La usamos para describir el cambio en el volumen registrado. En 2026 solo tenemos cinco meses, por lo que no comparamos su total con un año completo.

La suma anual coincide con los 5 065 065 registros. Esta comprobación corresponde al volumen inicial de la fuente; no representa una comparación entre datos originales y datos limpios.

## 3. Diccionario de datos

Elaboramos el diccionario mediante documentación semántica: cotejamos cada nombre de la cabecera con su definición oficial y registramos tipo, unidad y valores esperados. Lo hacemos para interpretar las variables de manera consistente. El orden de ocupación difiere entre la cabecera y la documentación, por lo que la correspondencia se establece por nombre, no solo por posición. [2]

| Variable | Tipo y unidad | Significado | Valores y observaciones |
| --- | --- | --- | --- |
| FecNac_Año | Origen: VARCHAR(4).
Análisis: año. | Año del nacimiento. | Año de cuatro dígitos; observado 2015–2026. |
| FecNac_Mes | Origen: VARCHAR(2).
Análisis: mes. | Mes del nacimiento. | Dos dígitos: 01–12. |
| PESO_NACIDO | Origen: INT(4).
Análisis: entero, g. | Peso al nacimiento, en gramos. | -1 sin información; valores numéricos observados. |
| TALLA_NACIDO | Origen: INT(4).
Análisis: decimal, cm. | Talla al nacimiento, en centímetros. | -1 sin información; se observan decimales. |
| DUR_EMB_PARTO | Origen: INT(2).
Análisis: entero, semanas. | Duración del embarazo al parto, en semanas. | Valor numérico; rango observado 3–99, sujeto a revisión. |
| Condicion_Parto | Origen: VARCHAR(50).
Análisis: texto/categoría. | Condición o modalidad del parto. | Eutócico, instrumentado, cesárea e IGNORADO. |
| sexo_nacido | Origen: VARCHAR(20).
Análisis: texto/categoría. | Sexo registrado del nacido vivo. | Masculino, femenino e IGNORADO observado. |
| Tipo_Parto | Origen: VARCHAR(20).
Análisis: ordinal. | Cantidad de nacidos del parto. | Único, doble, triple, más de tres e IGNORADO. |
| Edad_Madre | Origen: INT(2).
Análisis: entero, años. | Edad materna al nacimiento, en años. | Rango observado 0–61; cero requiere verificación. |
| Estado_Civil | Origen: VARCHAR(20).
Análisis: texto/categoría. | Estado civil de la madre. | Casada, conviviente, divorciada, separada, soltera, viuda e IGNORADO. |
| Nivel_Intrucción_Madre | Origen: VARCHAR(50).
Análisis: ordinal. | Nivel educativo materno. | Once categorías, desde ningún nivel hasta superior; incluye IGNORADO. |

En TALLA_NACIDO, el diccionario declara INT, pero su definición admite un decimal. Por ello distinguimos el tipo de origen de la representación analítica necesaria para describir lo observado.

## 3. Diccionario de datos (continuación)

| Variable | Tipo y unidad | Significado | Valores y observaciones |
| --- | --- | --- | --- |
| DESC_OCUPACION | Origen: VARCHAR(80).
Análisis: texto/categoría. | Ocupación declarada por la madre. | Texto libre; puede contener punto y coma. IGNORADO sin información. |
| Num_embar_madre | Origen: VARCHAR(5).
Análisis: ordinal. | Número de embarazos previos según el diccionario. | -1 (ignorado), 1, 2, 3, 4 y >=5. |
| Hijos_vivo_madre | Origen: VARCHAR(5).
Análisis: ordinal. | Número de hijos vivos de la madre. | -1 (ignorado), 1, 2, 3, 4 y >=5. |
| Hijos_fallec_madre | Origen: VARCHAR(5).
Análisis: ordinal. | Número de hijos fallecidos de la madre. | -1 (ignorado), 1, 2, 3, 4 y >=5; -1 no equivale a cero. |
| nacmuer_abort_madre | Origen: VARCHAR(10).
Análisis: ordinal. | Antecedentes de abortos o nonatos. | NINGUNO, IGNORADO, 1–10 y «11 a más». |
| Pais_Madre | Origen: VARCHAR(80).
Análisis: texto/categoría. | País de origen de la madre. | Texto; 127 valores distintos tras interpretar espacios laterales. |
| IdUbigeoInei | Origen: VARCHAR(6).
Análisis: código. | Código INEI del domicilio materno. | Seis dígitos o -1. Conservamos su interpretación como código. |
| Ipress | Origen: INT(6).
Análisis: código. | Código del establecimiento que registró el certificado. | Código de hasta seis dígitos o -1. |
| Lugar_Nacido | Origen: VARCHAR(50).
Análisis: texto/categoría. | Tipo de lugar del nacimiento. | Establecimiento, domicilio, centro de trabajo, vía pública, otro e IGNORADO. |
| Atiende_Parto | Origen: VARCHAR(50).
Análisis: texto/categoría. | Personal o persona que atendió el parto. | Trece categorías; incluye personal sanitario, familiar, partera e IGNORADO. |
| Financiador_Parto | Origen: VARCHAR(50).
Análisis: texto/categoría. | Financiamiento declarado de la atención. | Nueve categorías: SIS, EsSalud, particular, privados, sanidades e IGNORADO. |

Los valores agrupados como >=5 son categorías abiertas, no cantidades exactas. Tampoco podemos interpretar un -1 como ausencia del antecedente.

La descripción del domicilio no permite atribuir todos los nacimientos a un hospital. Tampoco podemos verificar la unicidad de una persona solo por coincidencia entre estos atributos.

## 4. Reporte de exploración gráfica

### 4.1. Evolución de los registros mensuales

Aplicamos análisis exploratorio de datos (EDA) para reconocer cambios de nivel y posibles patrones temporales antes del modelado. La descripción general considera el corte completo; para los patrones que orientarán los modelos utilizamos 2015–2023, nuestro entrenamiento inicial. Así mantenemos separada esta exploración de la selección de 2024 y la prueba de 2025.

![Figura 1. Conteos nacionales mensuales en el período de entrenamiento.](graficos/01_evolucion_mensual.png)

Obtuvimos cada punto contando los registros con el mismo año y mes de nacimiento: y(t) = número de registros del mes t. Elegimos un gráfico de líneas porque permite seguir la secuencia temporal sin confundir meses separados.

En este período, el mínimo mensual corresponde a 2015-02 con 30 354 registros y el máximo a 2018-03 con 44 521. Entre 2015 y 2018 aumenta el volumen anual; posteriormente cambia su trayectoria y en 2023 desciende a 410 495 registros.

El comportamiento nos indica que una sola media constante puede resultar insuficiente para describir toda la historia. Sin embargo, el gráfico no permite atribuir los cambios a causas demográficas ni separar los efectos de registro o cobertura. Esa diferencia importa porque nuestro objetivo son los nacidos vivos registrados en el CNV.

## 4. Reporte de exploración gráfica (continuación)

### 4.2. Perfil mensual relativo

![Figura 2. Índice mensual medio y rango entre cuartiles, nueve años de entrenamiento.](graficos/02_perfil_mensual.png)

Para comparar meses sin que los años de mayor volumen dominen el resultado, dividimos el conteo de cada mes entre el promedio mensual de su propio año. Aplicamos I(a,m) = 100 × y(a,m) / (N(a) / 12), donde N(a) es el total del año a. Después calculamos la media del índice para cada mes entre 2015 y 2023. Un índice de 100 equivale al promedio mensual de ese año.

La banda muestra los cuartiles 25 y 75 de los nueve índices correspondientes a cada mes; describe su variación entre años. Elegimos esta normalización descriptiva para comparar la posición relativa de los meses, sin convertirla en un pronóstico ni asumir que el patrón será constante.

El índice medio más alto corresponde a marzo (106,21) y el más bajo a noviembre (94,57). Esto aporta una señal para examinar componentes anuales al ajustar ETS y SARIMA, pero no demuestra por sí solo una estacionalidad estable.

No ajustamos los conteos por el número de días del mes. Por ello, parte de la diferencia puede relacionarse con la duración del calendario. Además, las variaciones entre años hacen necesario validar el pronóstico fuera de su historia de ajuste.

## 4. Reporte de exploración gráfica (continuación)

### 4.3. Distribución territorial

![Figura 3. Participación de los ámbitos territoriales en 2015–2023; excluye desconocidos del denominador.](graficos/03_distribucion_territorial.png)

Calculamos la participación como 100 × registros del territorio / total con domicilio identificado, usando exclusivamente el entrenamiento. El gráfico de barras permite comparar magnitudes sin presentar los conteos como tasas poblacionales.

Lima concentra 30,14 % de los registros identificados del entrenamiento. En el extremo de menor volumen se encuentra Moquegua, con 21 538 registros. Estas diferencias justifican revisar los errores por territorio y no depender únicamente de un resultado nacional.

Observamos registros en las 3 425 combinaciones territorio-mes del corte completo: 25 ámbitos por 137 meses. La presencia de datos en todas las combinaciones no demuestra que estén registrados todos los nacimientos reales.

## 5. Verificación de la calidad de los datos

### 5.1. Método e indicadores

Aplicamos perfilado de datos basado en reglas. Tomamos ISO/IEC 25012 como referencia para organizar la evaluación de calidad de datos estructurados y definimos indicadores operativos adecuados al CNV. Elegimos este enfoque porque permite identificar el tipo y la magnitud de cada incidencia. Evaluamos los indicadores por separado, sin convertirlos en una calificación global. [4]

| Aspecto | Regla o fórmula que aplicamos | Por qué la utilizamos |
| --- | --- | --- |
| Completitud | C(j) = 100 × (N − M(j)) / N. M(j) cuenta vacíos, -1 e IGNORADO de la variable j. | Distinguir un campo ocupado de un valor realmente informado. |
| Falta de información | F(j) = 100 × M(j) / N. | Comparar la magnitud de los códigos desconocidos entre variables. |
| Formato evaluable | V(j) = 100 × (K(j) − E(j)) / K(j). K(j) son valores informados y E(j), incumplimientos de la regla. | Verificar conversión numérica, códigos y dominios ordinales; no equivale a exactitud clínica. |
| Estructura original | S = 100 × (N − A) / N. A cuenta líneas con un número de campos distinto de 22. | Medir cuántas filas admiten una lectura directa de la estructura esperada. |
| Cobertura observada | 100 × combinaciones territorio-mes presentes / combinaciones esperadas. | Identificar meses ausentes por territorio, sin estimar cobertura poblacional. |

N representa los 5 065 065 registros revisados. Los códigos -1 e IGNORADO se consideran sin información donde aparecen como centinelas; cero se examina según el significado de cada variable. Para evaluar el formato no contamos los valores desconocidos como si fueran errores de conversión.

En año y mes comprobamos su formato y pertenencia al período disponible. Para el domicilio revisamos seis dígitos y un prefijo entre 01 y 25; esto no valida la existencia histórica de cada distrito. En los antecedentes verificamos las categorías del diccionario, incluida «11 a más». Los países y las IPRESS no se contrastaron con catálogos externos actualizados.

La información disponible permite evaluar estructura y coherencia interna. No contamos con un registro externo de nacimientos o versiones históricas del CNV para verificar exactitud individual, subregistro o demora de incorporación.

## 5. Verificación de la calidad (continuación)

### 5.2. Completitud por variable

No encontramos celdas físicamente vacías al interpretar la estructura, pero sí códigos que representan datos desconocidos. En la siguiente tabla mostramos su cantidad y el porcentaje de completitud calculado sobre todos los registros.

| Variable | Sin información | Falta (%) | Completitud (%) |
| --- | --- | --- | --- |
| FecNac_Año | 0 | 0,000 | 100,000 |
| FecNac_Mes | 0 | 0,000 | 100,000 |
| PESO_NACIDO | 1 338 | 0,026 | 99,974 |
| TALLA_NACIDO | 4 811 | 0,095 | 99,905 |
| DUR_EMB_PARTO | 0 | 0,000 | 100,000 |
| Condicion_Parto | 16 060 | 0,317 | 99,683 |
| sexo_nacido | 193 | 0,004 | 99,996190 |
| Tipo_Parto | 8 809 | 0,174 | 99,826 |
| Edad_Madre | 0 | 0,000 | 100,000 |
| Estado_Civil | 209 114 | 4,129 | 95,871 |
| Nivel_Intrucción_Madre | 2 776 | 0,055 | 99,945 |
| DESC_OCUPACION | 3 | 0,000059 | 99,999941 |
| Num_embar_madre | 51 354 | 1,014 | 98,986 |
| Hijos_vivo_madre | 39 060 | 0,771 | 99,229 |
| Hijos_fallec_madre | 4 912 089 | 96,980 | 3,020 |
| nacmuer_abort_madre | 430 066 | 8,491 | 91,509 |
| Pais_Madre | 0 | 0,000 | 100,000 |
| IdUbigeoInei | 9 181 | 0,181 | 99,819 |
| Ipress | 1 | 0,000020 | 99,999980 |
| Lugar_Nacido | 254 | 0,005 | 99,994985 |
| Atiende_Parto | 4 706 | 0,093 | 99,907 |
| Financiador_Parto | 40 771 | 0,805 | 99,195 |

La mayor falta de información corresponde a Hijos_fallec_madre: 4 912 089 registros (96,980 %). El código -1 no permite concluir que la madre no tuvo hijos fallecidos. También destacan nacmuer_abort_madre (8,491 %) y Estado_Civil (4,129 %).

Año y mes están informados en todos los registros. En el domicilio, 9 181 filas tienen -1, equivalentes a 0,181 %. Esta ausencia limita su asignación territorial, aunque siguen formando parte del volumen nacional.

## 5. Verificación de la calidad (continuación)

### 5.3. Incidencias estructurales y de representación

![Figura 4. Porcentaje sin información en las variables con al menos un caso.](graficos/04_sin_informacion.png)

Detectamos 402 líneas con más separadores de los esperados dentro del texto de ocupación. La proporción de filas con 22 campos en una lectura directa es 99,9921 %. Para poder perfilarlas interpretamos esos separadores como parte del texto, comprobando la posición de los diez campos finales. Esta interpretación de lectura no modifica el CSV original.

Pais_Madre presenta espacios laterales en 5 064 324 registros. Para contar sus categorías consultamos el texto sin esos espacios en memoria; conservamos el original. Registramos la incidencia porque puede generar comparaciones inconsistentes en una preparación posterior.

No encontramos incumplimientos en las reglas de conversión numérica y dominios ordinales comprobados. Esto no convierte valores numéricos extremos en observaciones necesariamente correctas. Tampoco atribuimos validez de catálogo a campos que no contrastamos con una referencia externa.

El corte termina en mayo de 2026. Por tanto, describe la disponibilidad de esa versión y no una situación actualizada al momento de presentar el proyecto. Sin fecha de registro o versiones anteriores tampoco podemos medir el retraso individual de incorporación al CNV.

## 5. Verificación de la calidad (continuación)

### 5.4. Revisión de valores extremos mediante IQR

Aplicamos la regla de Tukey como exploración de valores atípicos. Calculamos Q1, mediana y Q3 y definimos IQR = Q3 − Q1. Señalamos los valores menores que Q1 − 1,5 × IQR o mayores que Q3 + 1,5 × IQR. Elegimos esta regla porque resume la dispersión central sin depender de la media y permite localizar extremos para revisión. [5]

![Figura 5. Distribuciones numéricas del corte completo; los valores atípicos no se dibujan individualmente.](graficos/05_distribuciones_numericas.png)

| Variable | Mediana | Rango observado | Alertas IQR |
| --- | --- | --- | --- |
| Peso (g) | 3 270 | 30–8 000 | 156 281 |
| Talla (cm) | 49,5 | 22–5 334 | 207 287 |
| Gestación (semanas) | 39 | 3–99 | 129 818 |
| Edad materna (años) | 28 | 0–61 | 921 |

Calculamos los cuantiles mediante interpolación lineal en la posición (n − 1) × p, con p igual a 0,25, 0,50 o 0,75. Utilizamos todos los valores numéricos informados y excluimos los centinelas del cálculo estadístico, sin eliminar sus registros de la fuente.

El máximo de talla de 5 334 cm y las edades de cero requieren verificación. Las alertas IQR no son diagnósticos clínicos ni una orden de eliminación: una distribución de nacimientos puede contener valores poco frecuentes que sean reales.

## 6. Conclusiones de la comprensión de datos

La revisión confirma que contamos con información mensual continua desde enero de 2015 hasta mayo de 2026 y con registros en los 25 ámbitos territoriales. Esto permite plantear series por domicilio materno, manteniendo separados los 9 181 casos sin identificación territorial.

El diccionario aclara diferencias importantes: Tipo_Parto se refiere a la cantidad de nacidos; Condicion_Parto, a su modalidad; el ubigeo corresponde al domicilio y la IPRESS al registro del certificado. También distinguimos códigos desconocidos, categorías abiertas y campos que requieren conservar decimales.

La exploración del entrenamiento muestra cambios en el volumen y diferencias mensuales y territoriales. Estas observaciones orientan la comparación de ETS y SARIMA, pero la elección dependerá de la validación. Las incidencias de estructura, representación y valores extremos quedan identificadas para decidir su tratamiento durante la preparación.

## Referencias

[1] Ministerio de Salud. Registros de nacidos vivos en el Perú, 2026. Recurso con corte al 31/05/2026. https://www.datosabiertos.gob.pe/dataset/registros-de-nacidos-vivos-en-el-per%C3%BA-2026

[2] Ministerio de Salud. Diccionario de Datos – CNV. Documento oficial utilizado para interpretar las variables. https://www.datosabiertos.gob.pe/sites/default/files/Diccionario%20de%20Datos%20-%20CNV.pdf

[3] Rojas Paucar, W. (2026). Metodología CRISP-DM. Universidad Nacional de Moquegua. Complemento: IBM, Data Understanding Overview. https://www.ibm.com/docs/en/spss-modeler/19.0.0?topic=understanding-data-overview

[4] ISO/IEC 25012:2008. Data quality model. Referencia para organizar la revisión de calidad de datos estructurados. https://www.iso.org/standard/35736.html

[5] NIST/SEMATECH. e-Handbook of Statistical Methods, 1.3.3.7, Box Plot. https://www.itl.nist.gov/div898/handbook/eda/section3/boxplot.htm

Revisión y análisis: 30 de noviembre de 2026. Fuente conservada: corte CNV de mayo de 2026.
