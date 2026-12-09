# Fase 3. Preparación de los datos

PRONÓSTICO DEPARTAMENTAL DE NACIDOS VIVOS DE MADRES ADOLESCENTES DE 10 A 19 AÑOS EN EL PERÚ PARA 2026

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Revisión: 09/12/2026.

## Introducción

En la fase 2 describimos y diagnosticamos la fuente sin modificarla. En esta fase convertimos ese diagnóstico en un conjunto analítico para estudiar los nacimientos de madres de 10 a 19 años por departamento y mes. Seguimos las cinco tareas de preparación de CRISP-DM: seleccionar, limpiar, construir, integrar y formatear. Conservamos la fuente original y documentamos las decisiones que afectan el alcance, la estructura y los conteos. [1, 2]

La unidad de registro de la fuente es un nacido vivo registrado, no una madre única. Por ello, nuestros conteos representan registros de nacimientos; no estiman el número de madres ni una tasa de fecundidad.

## 1. Selección de los datos

### 1.1. Criterio y población objetivo

Seleccionamos los registros según la edad materna cumplida al parto: de 10 a 19 años inclusive. Conservamos el desglose de 10–14 y 15–19 años para describir la población sin cambiar la variable principal del pronóstico. La unidad analítica que construimos es el conteo mensual de nacidos vivos por departamento de domicilio materno.

| Variable seleccionada | Uso en la preparación | Justificación |
| --- | --- | --- |
| FecNac_Año | Situar el registro en el tiempo. | Forma el período mensual y permite comprobar que esté dentro del corte. |
| FecNac_Mes | Identificar el mes del nacimiento. | Define la frecuencia mensual de las series. |
| Edad_Madre | Delimitar la cohorte de 10–19 años y separar 10–14 de 15–19. | Es el criterio que define la problemática estudiada. |
| IdUbigeoInei | Asignar el prefijo departamental o clasificar el domicilio como desconocido. | Permite la desagregación territorial usando el domicilio habitual materno. |

La selección de estas cuatro columnas no equivale a eliminar columnas ni filas de la fuente original. Leemos los 22 campos para interpretar de forma segura cada registro; para construir el panel usamos las cuatro variables señaladas. Las otras 18 columnas permanecen en el archivo original y no condicionan qué nacimientos de madres adolescentes se cuentan.

### 1.2. Variables que no forman parte del panel

| Grupo | Variables | Motivo para no incorporarlas al panel |
| --- | --- | --- |
| Nacimiento y parto | PESO_NACIDO, TALLA_NACIDO, DUR_EMB_PARTO, Condicion_Parto, sexo_nacido y Tipo_Parto. | Describen características clínicas o del parto; no definen el conteo mensual territorial. |
| Características maternas | Estado_Civil, Nivel_Intrucción_Madre, DESC_OCUPACION y Pais_Madre. | No son necesarias para delimitar edad, mes o domicilio en este objetivo. |
| Antecedentes | Num_embar_madre, Hijos_vivo_madre, Hijos_fallec_madre y nacmuer_abort_madre. | No se utilizan para filtrar o ponderar los nacimientos seleccionados. |
| Registro y atención | Ipress, Lugar_Nacido, Atiende_Parto y Financiador_Parto. | No identifican el domicilio materno ni la variable objetivo mensual. |

El archivo contiene 5 065 065 registros del CNV entre enero de 2015 y mayo de 2026. La población objetivo comprende 667 429 registros (13,18 %): 26 072 de madres de 10–14 años y 641 357 de madres de 15–19 años. No tomamos una muestra; aplicamos el criterio de edad a la fuente completa.

## 2. Reporte de limpieza de los datos

Definimos reglas para las incidencias y controles identificados en la fase 2. La limpieza se limita a los campos que necesitamos para seleccionar y construir las series. No alteramos variables clínicas ni sociodemográficas que no forman parte del panel.

| Regla | Tratamiento aplicado | Resultado observado | Motivo |
| --- | --- | --- | --- |
| L01. Estructura | Reunimos los separadores adicionales del campo de texto DESC_OCUPACION cuando la línea conserva las condiciones estructurales esperadas. Si no las conserva, detenemos el proceso. | 402 líneas interpretadas en 22 campos; 10 pertenecen a la cohorte de 10–19 años. | Evitar que el texto libre desplace la edad, el ubigeo u otros campos y cambie los conteos. |
| L02. Espacios | Recortamos espacios laterales en año, mes, edad y ubigeo antes de validar. | 0 celdas seleccionadas necesitaron cambios. | Hacer comparables los valores sin modificar la fuente. |
| L03. Año y mes | Verificamos año de cuatro dígitos, mes de dos dígitos entre 01 y 12 y pertenencia al período enero de 2015–mayo de 2026. | 0 fechas inválidas; 137 meses consecutivos. | Impedir que registros fuera de fecha o con períodos inexistentes entren en las series. |
| L04. Edad materna | Exigimos un valor entero y seleccionamos 10 ≤ edad ≤ 19. | 667 429 registros dentro del alcance. Los 59 registros con edad 0–9 y los 4 397 577 con edad 20 o más quedan fuera de la población objetivo. | Aplicar la definición del problema, no corregir o descartar registros por una alerta clínica. |
| L05. Domicilio | Conservamos los códigos no identificables en la serie separada ND; no asignamos un departamento por inferencia. | 1 020 registros adolescentes con domicilio desconocido; 666 409 con domicilio identificado. | Mantener todos los nacimientos de la cohorte sin inventar su ubicación. |
| L06. Conservación | No imputamos valores, no eliminamos registros por peso, talla u otras características y no deduplicamos por igualdad de atributos. | 0 imputaciones y 0 duplicados eliminados. | La fuente no incluye un identificador de madre; compartir atributos no demuestra que un registro sea duplicado. |

La cifra de 4 397 636 registros fuera de la cohorte corresponde al alcance del estudio (edades 0–9 y 20 o más), no a registros defectuosos. Esos registros no forman parte del panel adolescente, pero permanecen intactos en la fuente. Dentro de los 667 429 registros seleccionados, el proceso de limpieza no elimina nacimientos.

Los espacios laterales y las alertas de peso, talla, edad gestacional u otras variables descritos en la fase 2 siguen siendo hallazgos de calidad de la fuente. No afirmamos haber limpiado esos campos, porque no se usan para construir la población ni el objetivo mensual.

## 3. Construcción de los datos

### 3.1. Conteos por edad, departamento y mes

Para cada registro seleccionado asignamos el mes del nacimiento, el grupo de edad y el prefijo departamental del domicilio materno. Después agregamos por grupo, departamento y mes. La operación equivale a contar registros dentro de cada combinación:

**N₁₀₋₁₉(d,t) = Σ 1(10 ≤ Edad_Madreᵢ ≤ 19, departamentoᵢ = d, mesᵢ = t).**

Construimos el total adolescente como la suma de los dos grupos:

**N₁₀₋₁₉(d,t) = N₁₀₋₁₄(d,t) + N₁₅₋₁₉(d,t).**

El indicador porcentual se calcula respecto de todos los nacidos vivos registrados en el mismo departamento y mes:

**Proporción₁₀₋₁₉(d,t) = 100 × N₁₀₋₁₉(d,t) / Total_CNV(d,t).**

El denominador incluye todas las edades. La proporción no es una tasa de fecundidad y el numerador sigue contando nacidos vivos registrados, no madres únicas.

| Etapa de construcción | Registros o filas | Qué representa |
| --- | ---: | --- |
| Cohorte seleccionada | 667 429 registros | Nacimientos registrados de madres de 10–19 años en la fuente completa. |
| Domicilio departamental identificado | 666 409 registros | Cohorte asignable a uno de los 25 ámbitos: 24 departamentos y Callao. |
| Domicilio desconocido | 1 020 registros | Cohorte mantenida aparte como ND, sin imputar el territorio. |
| Panel departamental | 3 425 filas | 25 ámbitos × 137 meses; cada fila resume un conteo mensual. |
| Serie nacional | 137 filas | Un total por mes, que incluye los domicilios identificados y desconocidos. |

La reducción de 667 429 registros individuales a 3 425 filas departamentales se debe a la agregación, no a una pérdida de nacimientos. En el panel 10–19 no hay meses con conteo cero; sí se conservan 271 ceros reales del subgrupo 10–14. No rellenamos con ceros combinaciones que no hayan sido observadas.

### 3.2. Diccionario de los datos construidos

El panel queda en formato largo: una fila por ámbito y mes. Conserva los dos subgrupos, el total adolescente, el denominador del CNV y la proporción. El identificador se guarda como texto para preservar los ceros iniciales.

| Campo | Tipo | Procedencia y significado |
| --- | --- | --- |
| id_serie | Texto | Prefijo departamental de IdUbigeoInei; PE identifica la serie nacional y ND el domicilio desconocido. |
| departamento | Texto | Nombre procedente del catálogo territorial de la fase 2; incluye PERÚ y DOMICILIO DESCONOCIDO en las series separadas. |
| fecha_mes | Texto con formato YYYY-MM-01 | Combinación de FecNac_Año y FecNac_Mes; el día 01 es una etiqueta técnica del mes. |
| anio | Entero | Año de FecNac_Año. |
| mes | Entero entre 1 y 12 | Mes de FecNac_Mes. |
| nacidos_10_14 | Entero no negativo | Conteo de registros de madres de 10–14 años. |
| nacidos_15_19 | Entero no negativo | Conteo de registros de madres de 15–19 años. |
| nacidos_10_19 | Entero no negativo | Suma de los dos grupos; variable principal del pronóstico. |
| total_cnv | Entero no negativo | Conteo de registros CNV de todas las edades para el mismo ámbito y mes. |
| proporcion_10_19_pct | Decimal | 100 × nacidos_10_19 / total_cnv; proporción descriptiva, no tasa. |

No generamos nacimientos sintéticos. Los campos derivados describen el período, el ámbito, los conteos y su proporción; cada conteo procede de registros efectivamente leídos.

## 4. Integración de los datos

Integramos los conteos con el catálogo de 25 ámbitos y un calendario mensual de 137 períodos. Utilizamos el prefijo del ubigeo y el mes como claves; antes de relacionar las tablas comprobamos la unicidad del catálogo, la continuidad del calendario y que los cruces no aumenten el número de filas.

| Componente | Clave de integración | Aporte | Control |
| --- | --- | --- | --- |
| Conteos por departamento y mes | id_serie + fecha_mes | Conteos 10–14, 15–19 y 10–19, total CNV y proporción. | Una fila por clave territorial-mensual. |
| Catálogo territorial | id_serie | Correspondencia entre códigos de ubigeo y nombres. | 25 códigos únicos; 24 departamentos y Callao. |
| Calendario | fecha_mes | Año, mes y posición ordinal del período. | 137 meses únicos y consecutivos desde 2015-01 hasta 2026-05. |
| Domicilio desconocido | ND + fecha_mes | Conteo mensual no asignable a un departamento. | Se conserva separado; no se reparte entre los territorios. |

La integración no añade población, costos, datos clínicos ni otra fuente externa. El denominador total_cnv se calcula a partir de los registros del mismo CNV, antes de restringir la cohorte por edad, para obtener la proporción adolescente de cada ámbito y mes.

### Conciliación de los conteos

Comprobamos, para cada mes, que el total nacional adolescente sea igual a la suma de los departamentos y el domicilio desconocido:

**Diferencia(t) = Nacional₁₀₋₁₉(t) − Σ Departamento₁₀₋₁₉(d,t) − ND₁₀₋₁₉(t) = 0.**

También verificamos que los dos grupos de edad sumen el total 10–19. Ambos controles tienen diferencia cero en los 137 meses. La serie nacional ya incluye los territorios y ND; no se suma de nuevo al panel.

## 5. Formato de los datos

### 5.1. Estructura de salida

Guardamos las tablas como CSV en UTF-8 con BOM y delimitador coma. El formato largo permite ordenar las observaciones en secuencia temporal y leer cada serie sin convertir departamentos en columnas. Los códigos se interpretan como texto; CSV no impone tipos automáticamente.

| Aspecto | Formato aplicado | Motivo |
| --- | --- | --- |
| Codificación y delimitador | UTF-8 con BOM; coma. | Mantener tildes y facilitar la lectura en herramientas compatibles. |
| Identificadores | Texto; códigos 01–25, PE y ND. | Preservar ceros iniciales y distinguir niveles. |
| Fecha mensual | YYYY-MM-01. | Usar una etiqueta uniforme y ordenable; no indica el día del nacimiento. |
| Año y mes | Enteros; mes 1–12. | Facilitar las validaciones temporales. |
| Conteos | Enteros no negativos. | Mantener la unidad de registros de nacidos vivos. |
| Proporción | Decimal porcentual. | Mostrar el peso relativo del grupo adolescente sobre el CNV del mismo ámbito-mes. |
| Clave del panel | id_serie + fecha_mes. | Evitar más de una observación para cada ámbito y período. |

| Conjunto de salida | Filas | Contenido |
| --- | ---: | --- |
| Panel departamental | 3 425 | 25 series territoriales × 137 meses. |
| Serie nacional | 137 | Conteo adolescente nacional y denominador CNV mensual. |
| Domicilio desconocido | 137 | Conteo adolescente mensual ND y denominador correspondiente. |
| Calendario mensual | 137 | Fechas consecutivas con año, mes y posición ordinal. |
| Catálogo territorial | 25 | Código, nombre del ámbito y prefijo de ubigeo. |

### 5.2. Cortes temporales y separación de historia y objetivos

Para preparar la evaluación histórica y la emisión correspondiente al corte disponible, organizamos cortes al 31 de mayo. En cada uno, la historia termina en mayo y las entradas describen junio–diciembre. Los valores observados del horizonte se conservan separados de las entradas; en 2026 no existen objetivos para junio–diciembre en el corte fuente.

| Corte | Meses de historia desde 2015-01 | Uso de los objetivos | Horizonte preparado |
| --- | ---: | --- | --- |
| C2019_05 | 53 | Selección inicial | 2019-06 a 2019-12 |
| C2020_05 | 65 | Selección inicial | 2020-06 a 2020-12 |
| C2021_05 | 77 | Evaluación retrospectiva | 2021-06 a 2021-12 |
| C2022_05 | 89 | Evaluación retrospectiva | 2022-06 a 2022-12 |
| C2023_05 | 101 | Evaluación retrospectiva | 2023-06 a 2023-12 |
| C2024_05 | 113 | Evaluación retrospectiva | 2024-06 a 2024-12 |
| C2025_05 | 125 | Evaluación retrospectiva | 2025-06 a 2025-12 |
| C2026_05 | 137 | Emisión 2026; sin objetivos futuros observados | 2026-06 a 2026-12 |

En cada corte formamos la historia hasta mayo, las entradas conocidas para los siete meses siguientes y, cuando existen, los objetivos observados en el archivo. El rezago anual de cada entrada toma el conteo del mismo mes del año anterior, que ya pertenece a la historia del corte. No usamos los valores objetivo futuros para construir las entradas. El corte 2026 prepara fechas y rezagos; no atribuye valores reales a junio–diciembre.

## 6. Reporte de registros totales estables

En esta fase, “registros totales estables” significa conservar los conteos de la cohorte seleccionada al transformar los registros individuales en agregados. No significa que los nacimientos mensuales sean constantes ni que la serie sea estadísticamente estacionaria.

| Etapa o conjunto | Filas | Registros adolescentes representados |
| --- | ---: | ---: |
| Fuente original del CNV | 5 065 065 | 667 429 dentro de la cohorte 10–19 |
| Selección de las cuatro columnas | 5 065 065 | 667 429 dentro de la cohorte 10–19 |
| Después de limpiar los campos seleccionados | 667 429 | 667 429 |
| Panel departamental | 3 425 | 666 409 |
| Domicilio desconocido (ND) | 137 | 1 020 |
| Serie nacional | 137 | 667 429 |

La selección de edad define qué registros pertenecen al estudio; por eso el panel adolescente no representa los 5 065 065 nacimientos de todas las edades. Una vez delimitada la población objetivo, no perdemos registros durante la limpieza ni la agregación:

**666 409 con domicilio identificado + 1 020 con domicilio desconocido = 667 429 registros adolescentes.**

Recalculamos esta igualdad por mes y comprobamos diferencia cero en todo el período. La serie nacional es un control agregado del mismo conjunto y no debe añadirse otra vez a las series departamentales y ND.

## 7. Cierre de la preparación

| Comprobación | Resultado |
| --- | --- |
| Fuente | 5 065 065 registros, 22 campos, enero de 2015–mayo de 2026; coincide con el corte perfilado en fase 2. |
| Selección | 667 429 registros de madres de 10–19 años; se conserva el desglose 10–14 y 15–19. |
| Limpieza estructural | 402 líneas con separadores adicionales interpretadas; 10 pertenecen a la cohorte. |
| Registros eliminados o imputados en la limpieza | Ninguno. |
| Panel | 25 ámbitos × 137 meses; clave territorial-mensual única. |
| Integración | Catálogo y calendario únicos; sin códigos ni meses sin correspondencia. |
| Conservación | 666 409 registros territoriales + 1 020 desconocidos = 667 429; conciliación mensual exacta. |
| Formato | CSV UTF-8 con BOM, códigos como texto y conteos mensuales en escala original. |
| Preparación temporal | Ocho cortes de mayo; objetivos futuros ausentes para la emisión 2026. |

La fase 3 transforma la comprensión de la fase 2 en series mensuales coherentes con el problema de maternidad adolescente. El panel mantiene separados los grupos de edad, conserva los domicilios desconocidos y permite comparar cada departamento con el total CNV del mismo período. Las particiones dejan la historia, las entradas y los objetivos en componentes distintos para que las etapas posteriores respeten el corte temporal.

## Referencias

[1] Ministerio de Salud del Perú. *Diccionario de Datos – Certificado de Nacido Vivo (CNV)*. Documentación usada para interpretar los campos de edad, fecha y domicilio. Véase también la procedencia de la fuente en `Datos/Documentacion/Procedencia_CNV.json`.

[2] Rojas Paucar, W. (2026). *Metodología CRISP-DM*. Universidad Nacional de Moquegua. Como complemento: IBM, *SPSS Modeler CRISP-DM Guide*, capítulo de preparación de datos. https://www.ibm.com/docs/en/SS3RA7_19.0.0/pdf/ModelerCRISPDM.pdf

Fuente de datos: Ministerio de Salud del Perú, Certificado de Nacido Vivo, corte al 31 de mayo de 2026. SHA-256: `9872da47c0b39e086176ef88cb0b283594f206033f0f8c5f1a82a72aa159705a`.
