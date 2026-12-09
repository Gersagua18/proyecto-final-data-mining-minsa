# Fase 2. Comprensión de los datos

PRONÓSTICO DEPARTAMENTAL DE NACIDOS VIVOS DE MADRES ADOLESCENTES DE 10 A 19 AÑOS EN EL PERÚ PARA 2026

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Revisión actualizada: 09/12/2026.

## 1. Recolección de los datos iniciales

Para responder cuántos nacimientos de madres adolescentes de 10 a 19 años se esperan en cada departamento al cierre de 2026 y qué territorios prevén aumentos frente a 2025, examinamos primero la fuente primaria del Certificado de Nacido Vivo (CNV) con corte al 31 de mayo de 2026 y la contrastamos con su diccionario oficial antes de aplicar cualquier filtro o transformación.

| Elemento | Descripción |
| --- | --- |
| Fuente principal | Registros administrativos del Certificado de Nacido Vivo (CNV), Ministerio de Salud del Perú (MINSA). |
| Recurso utilizado | DATOS_ABIERTOS_CNV_31052026.CSV (corte al 31 de mayo de 2026; SHA-256 verificado). |
| Unidad de registro | Una fila por nacido vivo registrado; un parto múltiple genera más de una fila y la base carece de identificador personal de la madre. |
| Población y unidad de análisis | Nacidos vivos de madres de 10 a 19 años cumplidos al parto, agregados por mes y departamento de domicilio materno, conservando los subgrupos 10–14 y 15–19 años. |
| Estructura física | Archivo CSV separado por punto y coma (;), codificación UTF-8, 22 variables y 857,24 MB. |
| Documentación contrastada | Diccionario oficial de datos del CNV, ficha local de procedencia y guía metodológica CRISP-DM del curso. |

### Cómo realizamos la revisión

Ejecutamos un perfilado secuencial completo (data profiling) en Python sobre los 5 065 065 registros del archivo original, verificando su huella SHA-256 y acumulando simultáneamente las distribuciones de toda la base y las del subconjunto de madres de 10 a 19 años (desglosado en 10–14 y 15–19 años) sin cargar la tabla individual completa en memoria.

| Tarea CRISP-DM | Método que aplicamos | Producto obtenido |
| --- | --- | --- |
| Recolectar los datos iniciales | Inventario de la fuente local, verificación del corte temporal y comprobación de huella criptográfica SHA-256. | Origen, integridad del archivo y condiciones de lectura documentadas. |
| Describir los datos | Perfilado secuencial completo de estructura, volumen global y volumen adolescente (10–14, 15–19 y 10–19) junto con documentación semántica. | Tablas de volumen, evolución anual y diccionario de las 22 variables. |
| Explorar los datos | Análisis exploratorio de datos (EDA) temporal, estacional y departamental mediante series mensuales, índices relativos y brechas regionales. | Cinco gráficos y diagnóstico de territorios con alta proporción o aumento reciente. |
| Verificar la calidad de los datos | Perfilado por reglas explícitas de completitud, formato, estructura, tramos de edad y valores extremos con criterio de Tukey (1,5 IQR). | Indicadores de calidad en el CNV completo y en 10–19 años, sin alterar la fuente. |

En esta segunda fase describimos la fuente original, exploramos sus patrones territoriales y diagnosticamos su calidad sin alterar el archivo CSV ni exportar todavía un conjunto limpio; las reglas de selección, normalización y construcción de los cortes históricos de mayo se ejecutan en la fase 3.

## 2. Descripción de los datos y determinación del volumen

El archivo reúne variables temporales del nacimiento, datos antropométricos del recién nacido, edad y características sociodemográficas de la madre, antecedentes obstétricos, domicilio habitual e información de atención del parto. Identificamos los 25 ámbitos territoriales del país (24 departamentos y el Callao) mediante el prefijo departamental del ubigeo de domicilio materno.

| Medida | Resultado | Cómo la obtuvimos |
| --- | --- | --- |
| Registros totales del CNV | 5 065 065 | Recorrido secuencial completo excluyendo únicamente la fila de cabecera; 111 431 430 celdas lógicas (N × 22). |
| Volumen físico y cobertura | 857,24 MB · 137 meses | 857 244 174 bytes verificados; serie mensual continua desde enero de 2015 hasta mayo de 2026. |
| Población objetivo (10–19 años) | 667 429 (13,18 %) | Registros con Edad_Madre entre 10 y 19 años cumplidos al momento del parto. |
| Subgrupo 10–14 años | 26 072 (0,51 % del CNV) | Adolescencia temprana; representa el 3,91 % de todos los nacimientos adolescentes del período. |
| Subgrupo 15–19 años | 641 357 (12,66 % del CNV) | Adolescencia tardía; concentra el 96,09 % de los nacimientos adolescentes registrados. |
| Domicilio identificado en 10–19 | 666 409 (99,85 %) | Ubigeo de seis dígitos con prefijo departamental válido (01 a 25) en los 24 departamentos y el Callao. |
| Domicilio desconocido en 10–19 | 1 020 (0,15 %) | Registros adolescentes con código -1 en IdUbigeoInei (74 en 10–14 y 946 en 15–19); en todo el CNV son 9 181. |

### Distribución anual general y por subgrupo adolescente

| Año | Meses | Total CNV | 10–14 años | 15–19 años | Total 10–19 | % sobre CNV | Var. 10–19 (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2015 | 12 | 417 414 | 1 910 | 62 641 | 64 551 | 15,46 | — |
| 2016 | 12 | 459 738 | 2 058 | 65 652 | 67 710 | 14,73 | 4,89 |
| 2017 | 12 | 480 488 | 2 446 | 67 285 | 69 731 | 14,51 | 2,98 |
| 2018 | 12 | 494 035 | 2 563 | 65 347 | 67 910 | 13,75 | -2,61 |
| 2019 | 12 | 485 271 | 2 483 | 61 209 | 63 692 | 13,13 | -6,21 |
| 2020 | 12 | 461 754 | 2 091 | 55 665 | 57 756 | 12,51 | -9,32 |
| 2021 | 12 | 462 658 | 2 492 | 54 607 | 57 099 | 12,34 | -1,14 |
| 2022 | 12 | 466 046 | 2 820 | 55 781 | 58 601 | 12,57 | 2,63 |
| 2023 | 12 | 410 495 | 2 452 | 47 709 | 50 161 | 12,22 | -14,40 |
| 2024 | 12 | 390 092 | 2 063 | 45 202 | 47 265 | 12,12 | -5,77 |
| 2025 | 12 | 376 837 | 1 908 | 42 236 | 44 144 | 11,71 | -6,60 |
| 2026 | 5 | 160 237 | 786 | 18 023 | 18 809 | 11,74 | — |

La variación anual de la última columna mide el cambio porcentual de los nacimientos en madres de 10 a 19 años respecto del año inmediato anterior: 100 × (N del año actual − N del año anterior) / N del año anterior. En 2026 el corte cubre únicamente cinco meses (18 809 nacimientos adolescentes: 786 de 10–14 años y 18 023 de 15–19), por lo que no se compara directamente con años cerrados de doce meses.

Entre 2017 y 2025 el volumen anual adolescente descendió de 69 731 a 44 144 nacimientos y su proporción sobre el total del CNV bajó de 15,46 % en 2015 a 11,71 % en 2025, aunque con un repunte intermedio en 2022 (58 601 registros, +2,63 %).

## 3. Diccionario de datos

Construimos el diccionario mediante documentación semántica, cotejando cada uno de los 22 nombres de la cabecera real del CSV con el diccionario oficial del MINSA y precisando su tipo analítico y su función dentro del estudio de maternidad adolescente. El cotejo se realiza por nombre de columna porque la posición de ocupación difiere en el documento de referencia.

| Variable | Tipo y unidad | Significado | Valores, rol y observaciones |
| --- | --- | --- | --- |
| FecNac_Año | Origen: VARCHAR(4).<br>Análisis: entero, año. | Año de ocurrencia del nacimiento. | Cuatro dígitos (2015–2026); 100 % completo. Define el eje temporal del panel. |
| FecNac_Mes | Origen: VARCHAR(2).<br>Análisis: entero, mes. | Mes de ocurrencia del nacimiento. | Dos dígitos (01–12); 100 % completo. Permite construir los 137 cortes mensuales. |
| PESO_NACIDO | Origen: INT(4).<br>Análisis: entero, g. | Peso del recién nacido en gramos. | -1 sin información; descriptivo neonatal (mediana 3 140 g en madres de 10–19 años). |
| TALLA_NACIDO | Origen: INT(4).<br>Análisis: decimal, cm. | Talla del recién nacido en centímetros. | -1 sin información; el archivo registra un decimal pese a declararse entero en origen. |
| DUR_EMB_PARTO | Origen: INT(2).<br>Análisis: entero, semanas. | Edad gestacional al parto en semanas. | Rango 3–99 en CNV (20–99 en 10–19 años); valores como 99 requieren cautela descriptiva. |
| Condicion_Parto | Origen: VARCHAR(50).<br>Análisis: nominal. | Modalidad clínica de atención del parto. | Eutócico, instrumentado, cesárea e IGNORADO. |
| sexo_nacido | Origen: VARCHAR(20).<br>Análisis: nominal. | Sexo registrado del nacido vivo. | Masculino, femenino e IGNORADO. |
| Tipo_Parto | Origen: VARCHAR(20).<br>Análisis: ordinal. | Multiplicidad del parto (nacidos por parto). | Único, doble, triple, más de tres e IGNORADO; explica por qué filas superan madres. |
| Edad_Madre | Origen: INT(2).<br>Análisis: entero, años. | Edad materna cumplida al nacimiento. | Rango 0–61 (100 % completo). Delimita la población objetivo 10–19 y el desglose 10–14 / 15–19. |
| Estado_Civil | Origen: VARCHAR(20).<br>Análisis: nominal. | Estado civil declarado de la madre. | Seis categorías más IGNORADO; en 10–19 años presenta 31,20 % sin información. |
| Nivel_Intrucción_Madre | Origen: VARCHAR(50).<br>Análisis: ordinal. | Nivel educativo alcanzado por la madre. | Once niveles desde sin instrucción hasta superior, más IGNORADO; se respeta el nombre original. |

En Edad_Madre verificamos que el 100 % de las filas contiene un número entero, lo que permite separar sin ambigüedad los grupos de 10–14 y 15–19 años. En TALLA_NACIDO el diccionario declara entero, pero los registros incluyen décimas de centímetro, por lo que conservamos su lectura decimal.

## 3. Diccionario de datos (continuación)

| Variable | Tipo y unidad | Significado | Valores, rol y observaciones |
| --- | --- | --- | --- |
| DESC_OCUPACION | Origen: VARCHAR(80).<br>Análisis: texto nominal. | Ocupación declarada por la madre. | Texto libre; incluye punto y coma interno en 402 filas (10 dentro de madres de 10–19 años). |
| Num_embar_madre | Origen: VARCHAR(5).<br>Análisis: ordinal. | Número de embarazos reportados. | -1 (ignorado), 1, 2, 3, 4 y categoría abierta >=5. |
| Hijos_vivo_madre | Origen: VARCHAR(5).<br>Análisis: ordinal. | Número de hijos actualmente vivos. | -1 (ignorado), 1, 2, 3, 4 y >=5. |
| Hijos_fallec_madre | Origen: VARCHAR(5).<br>Análisis: ordinal. | Antecedente de hijos nacidos vivos fallecidos. | -1 en 96,98 % del CNV (98,97 % en 10–19); -1 indica dato no informado, no equivale a cero. |
| nacmuer_abort_madre | Origen: VARCHAR(10).<br>Análisis: ordinal. | Antecedente de nacidos muertos o abortos. | NINGUNO, IGNORADO, 1–10 y categoría abierta «11 a más». |
| Pais_Madre | Origen: VARCHAR(80).<br>Análisis: texto nominal. | País de nacimiento u origen materno. | 127 países tras recortar espacios laterales presentes en casi toda la columna. |
| IdUbigeoInei | Origen: VARCHAR(6).<br>Análisis: código. | Código INEI del domicilio habitual materno. | Seis dígitos (prefijo 01–25 define departamento/Callao) o -1; variable geográfica del modelo. |
| Ipress | Origen: INT(6).<br>Análisis: código. | Establecimiento que registró el certificado. | Hasta seis dígitos o -1; ubica el registro administrativo, no el domicilio materno. |
| Lugar_Nacido | Origen: VARCHAR(50).<br>Análisis: nominal. | Ámbito físico donde ocurrió el nacimiento. | Establecimiento de salud, domicilio, centro de trabajo, vía pública, otro e IGNORADO. |
| Atiende_Parto | Origen: VARCHAR(50).<br>Análisis: nominal. | Profesional o persona que atendió el parto. | Trece categorías entre personal de salud, partera, familiar e IGNORADO. |
| Financiador_Parto | Origen: VARCHAR(50).<br>Análisis: nominal. | Seguro o fuente de financiamiento del parto. | Nueve categorías: SIS, EsSalud, privado, particular, sanidades e IGNORADO. |

Las categorías abiertas como >=5 o «11 a más» agrupan recuentos altos y no deben tratarse como números exactos; del mismo modo, el código -1 representa falta de información y nunca equivale a cero eventos.

La distinción entre IdUbigeoInei e Ipress es esencial para nuestro problema general: IdUbigeoInei ubica el departamento de residencia de la madre adolescente cuya demanda territorial queremos proyectar, mientras que Ipress identifica dónde se inscribió el certificado.

## 4. Exploración de los datos

### 4.1. Evolución mensual de los nacimientos en madres adolescentes

Aplicamos análisis exploratorio de datos (EDA) sobre los 137 meses disponibles para examinar la trayectoria conjunta de madres de 10 a 19 años y comparar por separado la adolescencia tardía (15–19) con la adolescencia temprana (10–14). La línea vertical punteada señala enero de 2021, donde se inician los cinco ejercicios cuyos cortes de mayo se evalúan retrospectivamente.

![Figura 1. Serie mensual nacional de nacidos vivos de madres de 10–19 años y desglose en 15–19 y 10–14 años (2015–mayo 2026).](graficos/01_evolucion_mensual.png)

En el agregado de 10 a 19 años, el máximo mensual ocurrió en marzo de 2017 con 6 210 nacimientos (5 999 de 15–19 y 211 de 10–14) y el mínimo en diciembre de 2025 con 3 387 (3 253 de 15–19 y 134 de 10–14). La curva superior evidencia tres etapas claras: crecimiento entre 2015 y 2017, descenso gradual con caída pronunciada en el cierre de 2020 y recuperación parcial en 2021–2022 seguida de una nueva reducción agregada entre 2023 y 2025.

El panel inferior confirma por qué conviene mantener visibles ambos subgrupos: mientras 15–19 años desciende de forma sostenida desde 2018, el grupo de 10–14 años alcanzó su pico histórico recién en 2022 (2 820 nacimientos anuales) antes de bajar a 1 908 en 2025. Estos cambios de nivel y pendiente descartan usar un promedio fijo y respaldan modelos que actualicen nivel y tendencia.

### 4.2. Perfil mensual relativo de la maternidad adolescente

![Figura 2. Índice estacional mensual medio y rango intercuartílico en nacimientos de madres de 10 a 19 años.](graficos/02_perfil_mensual.png)

Para evaluar si existe un patrón estacional dentro del año sin que el descenso secular de largo plazo distorsione la comparación, normalizamos cada mes respecto del promedio mensual de su propio año mediante I(a,m) = 100 × y(a,m) / (N(a) / 12), donde N(a) es el total anual de nacimientos de madres de 10 a 19 años en el año completo a. Calculamos el índice primero en el bloque previo a las pruebas (2015–2020, seis años) y lo contrastamos con los once años completos (2015–2025).

Ambos períodos muestran una forma anual muy consistente: los valores más altos se concentran en marzo (índice medio 104,50 en 2015–2020 y 104,71 en 2015–2025), mayo (103,00 y 104,13) y septiembre (104,57 y 104,10), mientras que los registros descienden sistemáticamente en febrero (94,68, influido por su menor número de días calendario) y en el bimestre noviembre–diciembre (94,64 y 94,20).

Para nuestro problema de pronóstico al corte de mayo, este patrón tiene una implicación directa: los siete meses pendientes (junio–diciembre) combinan un trimestre alto (julio–septiembre) y un trimestre bajo (octubre–diciembre), lo que justifica contrastar componentes estacionales de período 12 en ETS, SARIMA y la referencia estacional REF_12.

### 4.3. Brecha territorial, proporción adolescente y variación 2024–2025

![Figura 3. Proporción de nacimientos de madres de 10–19 años sobre el total departamental en 2025 y cambio absoluto frente a 2024.](graficos/03_distribucion_territorial.png)

La exploración departamental sustenta empíricamente la problemática planteada en la fase 1. Mientras en 2025 los nacimientos de madres de 10 a 19 años representaron el 11,71 % del CNV a nivel nacional, en Loreto alcanzaron el 24,49 % (4 659 de 19 023 nacimientos) y en Ucayali el 23,73 % (2 831 de 11 931), seguidos de Amazonas (18,92 %), San Martín (17,77 %), Cajamarca (15,35 %) y Tumbes (15,34 %). En contraste, Tacna (4,88 %), Arequipa (5,51 %), Moquegua (5,75 %) y Lima (6,68 %, aunque primera en volumen absoluto con 6 695 casos) registran proporciones inferiores a siete por ciento.

Además, el panel derecho confirma que entre 2024 y 2025 cinco departamentos incrementaron sus nacimientos adolescentes a contracorriente de la baja nacional: Ucayali (+226; +8,68 %), Loreto (+69; +1,50 %), Tumbes (+32; +6,30 %), Madre de Dios (+13; +2,61 %) y Amazonas (+3; +0,31 %). En las 3 425 combinaciones departamento-mes (25 × 137) el grupo integrado de 10–19 años no tiene ningún mes en cero, mientras que el subgrupo 10–14 presenta 271 celdas con cero, lo que respalda modelar la serie 10–19 por departamento y reportar 10–14 y 15–19 desagregados.

## 5. Verificación de la calidad de los datos

### 5.1. Método, indicadores y verificación de tramos de edad materna

Organizamos la verificación de calidad mediante reglas operativas inspiradas en el estándar ISO/IEC 25012 para datos estructurados, midiendo por separado completitud, validez formal, estructura física y cobertura espacio-temporal tanto en los 5 065 065 registros del CNV como en los 667 429 registros de madres adolescentes.

| Aspecto evaluado | Regla o fórmula operativa | Propósito en el diagnóstico |
| --- | --- | --- |
| Completitud | C(j) = 100 × (N − M(j)) / N, donde M(j) suma vacíos, -1 e IGNORADO. | Distinguir celdas físicamente llenas de información efectivamente disponible. |
| Falta de información | F(j) = 100 × M(j) / N, evaluada en el CNV total y en 10–19 años. | Comparar si la omisión de registro cambia dentro de las madres adolescentes. |
| Formato y dominio | V(j) = 100 × (K(j) − E(j)) / K(j) sobre los K(j) valores informados. | Comprobar conversión numérica, códigos de ubigeo y categorías del diccionario. |
| Estructura física | S = 100 × (N − A) / N, donde A cuenta filas con distinto de 22 campos. | Localizar separadores punto y coma no escapados sin modificar el CSV original. |
| Cobertura y ceros | Conteo de meses presentes y meses con valor cero en 25 × 137 celdas. | Verificar continuidad temporal para ETS/SARIMA y diferencias entre 10–14 y 10–19. |

| Tramo de Edad_Madre en el CNV | Registros | % del CNV | Lectura diagnóstica para el proyecto |
| --- | --- | --- | --- |
| Edad 0 (alerta) | 33 | 0,0007 | Valor biológicamente inviable como edad materna; alerta de digitación o centinela no documentado. |
| 1–9 años (alerta) | 26 | 0,0005 | Edades inferiores al umbral de estudio; requieren revisión específica y quedan fuera del rango 10–19. |
| 10–14 años (adolescencia temprana) | 26 072 | 0,5147 | Subgrupo objetivo de mayor vulnerabilidad clínica; presenta 271 celdas departamento-mes con cero registros. |
| 15–19 años (adolescencia tardía) | 641 357 | 12,6624 | Subgrupo mayoritario de la población objetivo (96,09 % del total adolescente); sin meses vacíos por departamento. |
| 20–34 años | 3 427 497 | 67,6694 | Grupo adulto joven de referencia demográfica; concentra dos tercios del CNV. |
| 35–49 años | 969 208 | 19,1352 | Edad materna adulta tardía; fuera de la población objetivo del pronóstico adolescente. |
| 50 años a más | 872 | 0,0172 | Cola superior hasta 61 años; casos poco frecuentes fuera del alcance del estudio. |

La revisión específica de Edad_Madre confirma 0 valores faltantes en toda la base, pero identifica 59 registros con edades atípicas inferiores a 10 años (33 con valor 0 y 26 entre 1 y 9 años) y 872 registros de 50 a 61 años. Delimitar el estudio en 10 a 19 años aísla exactamente los 667 429 nacimientos adolescentes sin arrastrar el centinela no documentado de edad cero.

### 5.2. Completitud por variable en el CNV y en madres de 10 a 19 años

No existen celdas físicamente vacías tras interpretar las filas, pero sí códigos centinela (-1 e IGNORADO). La tabla compara su incidencia en todo el CNV frente al subconjunto de madres de 10 a 19 años.

| Variable | Sin info. CNV | Falta CNV (%) | Sin info. 10–19 | Completitud 10–19 (%) |
| --- | --- | --- | --- | --- |
| FecNac_Año | 0 | 0,000 | 0 | 100,000 |
| FecNac_Mes | 0 | 0,000 | 0 | 100,000 |
| PESO_NACIDO | 1 338 | 0,026 | 219 | 99,967 |
| TALLA_NACIDO | 4 811 | 0,095 | 716 | 99,893 |
| DUR_EMB_PARTO | 0 | 0,000 | 0 | 100,000 |
| Condicion_Parto | 16 060 | 0,317 | 2 792 | 99,582 |
| sexo_nacido | 193 | 0,004 | 32 | 99,995 |
| Tipo_Parto | 8 809 | 0,174 | 1 361 | 99,796 |
| Edad_Madre | 0 | 0,000 | 0 | 100,000 |
| Estado_Civil | 209 114 | 4,129 | 208 253 | 68,798 |
| Nivel_Intrucción_Madre | 2 776 | 0,055 | 293 | 99,956 |
| DESC_OCUPACION | 3 | 0,000 | 1 | 100,000 |
| Num_embar_madre | 51 354 | 1,014 | 10 358 | 98,448 |
| Hijos_vivo_madre | 39 060 | 0,771 | 7 941 | 98,810 |
| Hijos_fallec_madre | 4 912 089 | 96,980 | 660 560 | 1,029 |
| nacmuer_abort_madre | 430 066 | 8,491 | 66 575 | 90,025 |
| Pais_Madre | 0 | 0,000 | 0 | 100,000 |
| IdUbigeoInei | 9 181 | 0,181 | 1 020 | 99,847 |
| Ipress | 1 | 0,000 | 0 | 100,000 |
| Lugar_Nacido | 254 | 0,005 | 53 | 99,992 |
| Atiende_Parto | 4 706 | 0,093 | 766 | 99,885 |
| Financiador_Parto | 40 771 | 0,805 | 3 816 | 99,428 |

Las cuatro variables requeridas para construir y desagregar las series territoriales presentan calidad sobresaliente en madres de 10 a 19 años: FecNac_Año, FecNac_Mes y Edad_Madre tienen 100,000 % de completitud, e IdUbigeoInei alcanza 99,847 % (solo 1 020 registros con -1, equivalentes a 0,153 %). En cambio, Estado_Civil concentra en las adolescentes casi toda la omisión del país: 208 253 de los 209 114 registros IGNORADO del CNV ocurren en madres de 10 a 19 años (31,202 % sin dato, asociado a minoría de edad).

### 5.3. Incidencias estructurales y de representación

![Figura 4. Comparación del porcentaje sin información (-1 o IGNORADO) en el CNV completo y en madres de 10 a 19 años.](graficos/04_sin_informacion.png)

Detectamos 402 líneas físicas del CSV con más de 21 separadores punto y coma porque el texto libre de DESC_OCUPACION incluye ese carácter sin comillas (estructura directa válida en el 99,9921 % del CNV). Diez de esas 402 líneas corresponden a madres de 10 a 19 años. Comprobamos que los diez campos finales —incluido IdUbigeoInei en la quinta posición desde el final— permanecen intactos, lo que permite reconstruir los 22 campos en la fase 3 sin perder ni desalinear ningún nacimiento adolescente.

Asimismo, Pais_Madre contiene espacios en blanco laterales en 5 064 324 filas del CNV (667 420 dentro de 10–19 años). En las variables evaluables con reglas formales (año, mes, peso, talla, gestación, edad, antecedentes ordinales, ubigeo informado e IPRESS) los valores no faltantes cumplieron al 100 % su formato esperado. Al tratarse de un único corte al 31 de mayo de 2026, queda documentado que las evaluaciones en cortes pasados de mayo son retrospectivas respecto de posibles inscripciones tardías.

### 5.4. Revisión de valores extremos mediante IQR

Aplicamos el criterio exploratorio de Tukey sobre las variables cuantitativas calculando Q1, mediana y Q3 por interpolación lineal y marcando como alerta toda observación fuera de [Q1 − 1,5 × IQR, Q3 + 1,5 × IQR], excluyendo únicamente los códigos -1 del cálculo estadístico.

![Figura 5. Diagramas de caja y bigotes (1,5 IQR) de peso, talla y gestación en madres de 10–19 años y edad materna en el CNV.](graficos/05_distribuciones_numericas.png)

| Variable analizada | Ámbito | Mediana | Rango observado | Alertas 1,5 IQR (%) |
| --- | --- | --- | --- | --- |
| Peso al nacer (g) | Madres 10–19 años | 3 140 | 300–6 200 | 19 491 (2,92 %) |
| Talla al nacer (cm) | Madres 10–19 años | 49,0 | 22–5 250 | 37 207 (5,58 %) |
| Gestación (semanas) | Madres 10–19 años | 39 | 20–99 | 17 989 (2,70 %) |
| Edad materna (años) | CNV completo | 28 | 0–61 | 921 (0,02 %) |

En los recién nacidos de madres de 10 a 19 años, el peso mediano al nacer es 3 140 g (130 g inferior a la mediana general del CNV de 3 270 g) y la talla mediana es 49,0 cm. El máximo observado de talla (5 250 cm en adolescentes y 5 334 cm en el CNV) evidencia valores ingresados sin separador decimal (por ejemplo, 52,5 cm). Estas alertas no justifican eliminar filas de nuestro conteo de nacimientos, pues cada fila sigue representando un nacido vivo válido para la serie territorial.

## 6. Conclusiones de la comprensión de los datos

La recolección y verificación del CNV con corte al 31 de mayo de 2026 confirma una base íntegra de 5 065 065 registros distribuidos en 137 meses consecutivos (enero de 2015 a mayo de 2026), dentro de la cual se identifican exactamente 667 429 nacidos vivos de madres adolescentes de 10 a 19 años: 26 072 en el subgrupo de 10–14 años y 641 357 en el de 15–19 años.

La exploración territorial demuestra con evidencia cuantitativa la necesidad del pronóstico departamental planteado en la fase 1: departamentos amazónicos y del norte como Loreto (24,49 %), Ucayali (23,73 %), Amazonas (18,92 %), San Martín (17,77 %) y Tumbes (15,34 %) duplican la proporción nacional de maternidad adolescente (11,71 % en 2025), y cinco territorios aumentaron sus registros en 2025 pese al descenso agregado del país. Asimismo, el índice mensual confirma picos recurrentes en marzo y septiembre frente a caídas en febrero, noviembre y diciembre.

El diagnóstico de calidad respalda plenamente las decisiones técnicas para la fase 3 de preparación de datos: (1) FecNac_Año, FecNac_Mes y Edad_Madre cuentan con 100 % de completitud; (2) las 10 filas adolescentes afectadas por punto y coma interno en DESC_OCUPACION se recuperan sin pérdida reconstruyendo la columna de texto libre; (3) los 1 020 nacimientos adolescentes con IdUbigeoInei igual a -1 deben conservarse en una serie separada de domicilio desconocido para que la suma territorial concilie al 100 % con el total nacional; y (4) la ausencia total de ceros mensuales en 10–19 años (frente a 271 celdas con cero en 10–14) permite entrenar modelos ETS y SARIMA consistentes por departamento manteniendo el desglose 10–14 y 15–19 disponible en el panel.
