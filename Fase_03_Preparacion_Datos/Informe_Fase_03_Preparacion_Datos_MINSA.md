# Fase 3. Preparación de los datos

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Revisión integral: 07/12/2026.

## 1. Selección de los datos

Transformamos la fuente individual en series mensuales para el pronóstico. La preparación parte del diagnóstico de la fase 2 y sigue cinco tareas: seleccionar, limpiar, construir, integrar y formatear los datos. En cada paso comprobamos que los conteos sigan representando la misma fuente. [1, 2]

### 1.1. Criterio de selección

Seleccionamos las variables por su relación con la unidad de análisis: año y mes sitúan el nacimiento en el tiempo y el ubigeo permite identificar el domicilio materno. Estos tres campos bastan para construir el conteo mensual que utilizan ETS y SARIMA.

| Variable seleccionada | Utilización | Justificación |
| --- | --- | --- |
| FecNac_Año | Identificar el año. | Permite situar cada registro en la historia de la serie. |
| FecNac_Mes | Identificar el mes. | Establece la frecuencia mensual del pronóstico. |
| IdUbigeoInei | Obtener el prefijo territorial. | Representa el domicilio materno; conserva aparte los valores desconocidos. |

### 1.2. Variables que quedan fuera del panel

| Grupo | Variables | Motivo |
| --- | --- | --- |
| Nacimiento y parto | PESO_NACIDO, TALLA_NACIDO, DUR_EMB_PARTO, Condicion_Parto, sexo_nacido y Tipo_Parto. | Describen al nacido o al parto; no intervienen en el conteo por mes y domicilio. |
| Características maternas | Edad_Madre, Estado_Civil, Nivel_Intrucción_Madre, DESC_OCUPACION y Pais_Madre. | No son necesarias para definir la variable objetivo territorial. |
| Antecedentes | Num_embar_madre, Hijos_vivo_madre, Hijos_fallec_madre y nacmuer_abort_madre. | No se utilizarán para condicionar qué nacimientos contamos. |
| Registro y atención | Ipress, Lugar_Nacido, Atiende_Parto y Financiador_Parto. | No definen el domicilio materno ni la frecuencia mensual. |

Seleccionamos tres de las 22 variables y conservamos los 5 065 065 registros de enero de 2015 a mayo de 2026. Dejar 19 columnas fuera del panel no significa eliminar sus nacimientos. Tampoco seleccionamos una muestra: utilizamos la fuente completa.

## 2. Reporte de limpieza de los datos

Definimos una regla para cada incidencia relevante del diagnóstico. Registramos qué tratamiento se aplica, cuántas líneas o celdas afecta y qué ocurre con el total. De esta manera, el reporte de limpieza distingue las correcciones efectivas de los controles que no requirieron cambios. [2]

| Regla | Tratamiento aplicado | Resultado | Por qué lo aplicamos |
| --- | --- | --- | --- |
| L01. Estructura | Recompusimos la lectura de las líneas con separadores dentro de ocupación, conservando el texto y la posición de los campos finales. | 402 líneas interpretadas en 22 campos. | Evitar que un separador de texto desplace el ubigeo o haga perder un nacimiento. |
| L02. Espacios | Aplicamos eliminación de espacios laterales en año, mes y ubigeo antes de validarlos. | 0 celdas seleccionadas requirieron cambios. | Asegurar comparaciones consistentes y documentar el efecto real de la regla. |
| L03. Año y mes | Verificamos cuatro dígitos para el año, dos para el mes, mes 01–12 y pertenencia al corte. | 0 fechas inválidas. | Evitar asignar registros a períodos inexistentes o fuera del estudio. |
| L04. Domicilio | Clasificamos el código -1 como domicilio desconocido y lo conservamos por mes. | 9 181 registros separados para control. | Mantener su contribución nacional sin inventar una ubicación. |
| L05. Conservación | Mantuvimos los registros sin aplicar exclusiones clínicas, imputaciones o deduplicación por atributos. | 0 registros eliminados; 0 imputaciones. | El objetivo es contar registros; compartir atributos no demuestra duplicación. |

Para L01 comprobamos que el exceso de separadores se concentra en el campo de ocupación y que los diez campos siguientes conservan la estructura esperada. Si una línea no cumpliera esas condiciones, la preparación se detendría para revisarla. En este corte, las 402 incidencias resultaron interpretables y sus posiciones coinciden con las identificadas en la fase 2.

Los espacios observados en Pais_Madre y las alertas de peso, talla o edad permanecen documentados en la comprensión de datos. Como esas variables no forman parte del panel elegido, no las modificamos ni las usamos para retirar nacimientos. La fuente original conserva su contenido.

## 3. Construcción de los datos

### 3.1. Conteos mensuales

Aplicamos agregación por claves, equivalente a una operación GROUP BY por territorio y mes. Durante la lectura asignamos cada registro a su período y al prefijo de domicilio, y acumulamos una unidad. Elegimos este procedimiento porque transforma la información individual en la variable mensual que queremos pronosticar.

La regla es y(d,t) = suma de 1 para los registros cuyo departamento es d y cuyo mes es t. Para la serie nacional contamos todos los registros del mes, incluidos los de domicilio desconocido. Estos últimos también se resumen en una serie de control independiente.

![Figura 1. Conservación de registros al pasar de la fuente individual a las series mensuales.](graficos/01_preparacion_y_conservacion.png)

Construimos 3 425 filas de territorio-mes: 25 ámbitos por 137 meses. Representan 5 055 884 registros con domicilio identificado. Los 9 181 registros restantes se conservan en 137 conteos mensuales de domicilio desconocido; la serie nacional contiene también 137 meses.

La reducción del número de filas se debe a la agregación. Una fila mensual resume varios registros; no representa un nacimiento individual. Encontramos observaciones en todas las combinaciones de los 25 ámbitos y los 137 meses, por lo que no fue necesario completar meses ausentes con ceros.

## 3. Construcción de los datos (continuación)

### 3.2. Diccionario de los datos preparados

Construimos seis campos analíticos a partir de las tres variables seleccionadas. El código identifica la serie, la fecha sitúa el mes y el conteo expresa la variable objetivo. Los nombres territoriales se incorporan con el catálogo descrito en la integración.

| Campo | Tipo | Procedencia y significado |
| --- | --- | --- |
| id_serie | Texto de dos caracteres; PE/ND en series separadas | Prefijo del ubigeo. Identifica el ámbito, sin perder ceros iniciales. |
| departamento | Texto | Catálogo territorial de fase 2. Permite interpretar el código territorial. |
| fecha_mes | Fecha YYYY-MM-01 | Año y mes del nacimiento. Etiqueta mensual; el día 01 no es el día real del nacimiento. |
| anio | Entero | FecNac_Año. Conserva el año para ordenar y verificar. |
| mes | Entero 1–12 | FecNac_Mes. Representa el mes del calendario. |
| nacidos_vivos | Entero no negativo | Conteo de registros por clave. Variable objetivo del pronóstico; no es una tasa. |

### Ejemplo del resultado construido

| Código | Departamento | Mes | Nacidos vivos |
| --- | --- | --- | --- |
| 01 | Amazonas | 2015-01-01 | 356 |
| 01 | Amazonas | 2015-02-01 | 381 |
| 01 | Amazonas | 2015-03-01 | 401 |

Asignamos el día 01 únicamente como etiqueta técnica del mes. La fuente contiene año y mes, por lo que esa fecha no indica el día real de nacimiento. Los códigos PE y ND se utilizan en las series separadas de total nacional y domicilio desconocido.

No generamos nacimientos sintéticos. Los nuevos atributos describen el período y el ámbito; el valor de nacidos_vivos se obtiene de registros efectivamente leídos.

## 4. Integración de los datos

Aplicamos integración por claves para relacionar los conteos con el catálogo territorial y el calendario mensual. Programamos la búsqueda de cada clave mediante diccionarios; esta operación corresponde a una relación de muchos registros mensuales con una sola fila de catálogo o de calendario.

| Componente | Clave | Contenido integrado | Comprobación |
| --- | --- | --- | --- |
| Conteos de nacimientos | Código territorial y mes. | Cantidad de registros por combinación. | Una fila por territorio-mes. |
| Catálogo territorial | id_serie. | Nombre de los 24 departamentos y Callao, consistente con la fase 2. | 25 códigos únicos; ninguna clave repetida. |
| Calendario mensual | fecha_mes. | Año, mes y posición dentro de la secuencia mensual. | 137 meses únicos y consecutivos. |

Elegimos una integración de muchos a uno porque el nombre de un departamento debe corresponder siempre al mismo código y cada mes debe aparecer una sola vez en el calendario. Si una clave se repitiera, el cruce podría multiplicar filas y alterar los totales. Por eso comprobamos unicidad antes de relacionar los datos.

| Control de integración | Resultado |
| --- | --- |
| Filas del panel antes y después | 3 425; no aparecen filas adicionales por los cruces. |
| Total representado por el panel | 5 055 884 registros con domicilio identificado. |
| Códigos sin correspondencia en el panel | 0. |
| Meses sin correspondencia en calendario | 0. |
| Domicilios desconocidos | 9 181, conservados en la serie ND y en el total nacional. |

La integración relaciona los conteos con un catálogo de 25 ámbitos y con un calendario de 137 meses. El catálogo aporta los nombres territoriales; el calendario permite comprobar la continuidad y obtener año y mes. La posición ordinal queda en la tabla auxiliar de calendario y el panel conserva sus seis campos definidos.

Mantenemos separadas las series departamentales, la nacional y la de desconocidos. La nacional ya incluye a las otras dos y no debe sumarse de nuevo para calcular un total.

## 5. Formato de los datos

### 5.1. Estructura y lectura

Dimos a las series un formato tabular largo: cada fila representa una serie y un mes. Ordenamos primero por código de serie y después por fecha. Este formato permite recorrer cada historia en orden y evita confundir columnas territoriales con observaciones de tiempo.

| Aspecto | Decisión aplicada | Motivo |
| --- | --- | --- |
| Codificación y separador | CSV en UTF-8 con BOM y coma como delimitador. | Conservar tildes y facilitar una lectura consistente. |
| Identificadores | Lectura como texto; códigos 01–25, PE y ND. | Preservar los ceros iniciales y distinguir los niveles. |
| Fecha mensual | YYYY-MM-01, con frecuencia mensual. | Definir un índice temporal ordenable y uniforme. |
| Año y mes | Enteros, con mes entre 1 y 12. | Comprobar el calendario y generar entradas temporales. |
| Variable objetivo | Conteo entero no negativo. | Conservar la unidad de registros de nacidos vivos. |
| Clave del panel | id_serie junto con fecha_mes. | Evitar más de una fila para la misma serie y mes. |
| Orden | Serie y mes en orden ascendente. | Entregar historias regulares a ETS y SARIMA. |

Los códigos se mantienen como texto en las funciones de lectura. Al abrir una tabla con otra herramienta también debe respetarse esa definición, ya que el CSV por sí solo no impone tipos de datos.

| Conjunto preparado | Filas | Función |
| --- | --- | --- |
| Panel departamental | 3 425 | Pronóstico y evaluación por territorio. |
| Serie nacional | 137 | Referencia complementaria, evaluada por separado. |
| Domicilio desconocido | 137 | Control de conservación de los registros. |
| Calendario | 137 | Verificación de frecuencia y relación con año/mes. |
| Catálogo territorial | 25 | Correspondencia entre código y nombre. |

Conservamos los conteos en su escala original. Si un ajuste posterior requiere una transformación o un escalado, sus parámetros deberán estimarse con la historia de entrenamiento de cada origen.

## 5. Formato de los datos (continuación)

### 5.2. Particiones temporales

Aplicamos separación cronológica con origen móvil y ventana expansiva. La historia comienza en enero de 2015 y crece hasta el cierre de cada origen; el horizonte contiene los meses siguientes. Elegimos este diseño para evaluar pronósticos sin mezclar observaciones futuras con su historia de ajuste. [3]

| Ventana | Origen | Meses de historia | Horizonte y uso |
| --- | --- | --- | --- |
| V2024_S1 | 2023-12 | 108 | 2024-01 a 2024-06; validación |
| V2024_S2 | 2024-06 | 114 | 2024-07 a 2024-12; validación |
| T2025_S1 | 2024-12 | 120 | 2025-01 a 2025-06; prueba |
| T2025_S2 | 2025-06 | 126 | 2025-07 a 2025-12; prueba |
| C2026_PARCIAL | 2025-12 | 132 | 2026-01 a 2026-05; contraste |
| DEMO2026 | 2026-05 | 137 | 2026-06 a 2026-11; demostración |

![Figura 2. Separación entre historia disponible y meses del horizonte en cada ventana.](graficos/02_ventanas_temporales.png)

Para un origen o, utilizamos como historia los valores y(t) con t menor o igual que o. Los objetivos corresponden a o+1 hasta o+h. Las ventanas de validación tienen seis meses; el contraste de 2026 tiene cinco porque el corte termina en mayo.

La prueba de 2025 mantiene separadas las configuraciones seleccionadas de los resultados que se usarán para evaluarlas. En el segundo semestre se podrá actualizar el ajuste con la historia ya transcurrida, conservando las decisiones de configuración fijadas antes de la prueba.

## 5. Formato de los datos (continuación)

### 5.3. Historia, entradas y objetivos

Separamos tres componentes: la historia observada hasta el origen, las entradas conocidas para el horizonte y los valores objetivo. La lectura destinada al modelado entrega historia y entradas; los objetivos se consultan de forma separada para validar o evaluar.

Incluimos calendario y rezago anual en las entradas. El rezago se obtiene mediante r12(o,h) = y(o+h−12), donde o es el origen y h el paso del horizonte. Como el horizonte máximo es seis meses, ese valor pertenece siempre a la historia previa al origen.

| Mes del horizonte | Paso | Mes de origen del rezago | Rezago anual: Amazonas |
| --- | --- | --- | --- |
| 2024-01 | 1 | 2023-01 | 418 |
| 2024-02 | 2 | 2023-02 | 399 |
| 2024-03 | 3 | 2023-03 | 468 |
| 2024-04 | 4 | 2023-04 | 383 |
| 2024-05 | 5 | 2023-05 | 439 |
| 2024-06 | 6 | 2023-06 | 414 |

El ejemplo corresponde al origen diciembre de 2023. Para enero–junio de 2024 utilizamos los valores de enero–junio de 2023 como rezago. Todos estaban contenidos en la historia al cierre del origen; ningún objetivo del horizonte se utiliza para construir esas entradas.

ETS y SARIMA recibirán las historias mensuales de conteos. El rezago anual permite preparar la referencia del mismo mes del año anterior; los campos de calendario identifican las fechas del horizonte. No necesitamos imputar valores del futuro para completar las entradas.

### Demostración desde el corte disponible

También preparamos seis meses de entradas para junio–noviembre de 2026, con origen mayo de 2026. No tienen objetivos observados en esta fuente y no los rellenamos con cero. Su uso será una demostración histórica del procedimiento, diferenciada de la validación y la prueba.

## 5.4. Diccionario de las entradas del pronóstico

Cada ventana tiene una tabla de entradas con ocho campos. Identifican la serie, el origen y los meses futuros y conservan el valor del año anterior para calcular REF_12. La tabla de objetivos guarda aparte el conteo observado cuando está disponible.

| Campo | Tipo | Significado y uso |
| --- | --- | --- |
| id_serie | Texto | Código territorial de dos caracteres o PE para la serie nacional. |
| departamento | Texto | Nombre que permite interpretar el código de la serie. |
| origen | YYYY-MM | Último mes de la historia que puede recibir el ajuste. |
| fecha_mes | YYYY-MM-01 | Mes para el que se emite el pronóstico. |
| anio | Entero | Año del mes que se pronostica. |
| mes | Entero 1–12 | Mes del calendario del horizonte. |
| horizonte | Entero | Paso desde el origen: 1–6; en el contraste parcial, 1–5. |
| rezago_12 | Entero no negativo | Conteo del mismo mes del año anterior, obtenido de la historia del propio origen. |

ETS y SARIMA reciben la historia de nacidos_vivos. El rezago anual se utiliza para la referencia y para comprobar las entradas; no se incorpora como una variable externa de esos modelos.

Por ejemplo, para el origen diciembre de 2023, enero de 2024 es el paso 1 y su rezago corresponde a enero de 2023. La lectura comprueba esa relación antes de modelar.

## 6. Reporte de registros totales estables

Utilizamos este control para comprobar la conservación del número de registros durante la preparación. La estabilidad se refiere al total representado antes y después de las transformaciones; no significa que los nacimientos mensuales sean constantes ni que la serie sea estadísticamente estacionaria.

| Etapa o conjunto | Filas | Registros representados |
| --- | --- | --- |
| Fuente original | 5 065 065 | 5 065 065 |
| Después de seleccionar | 5 065 065 | 5 065 065 |
| Después de limpiar | 5 065 065 | 5 065 065 |
| Panel departamental | 3 425 | 5 055 884 |
| Domicilio desconocido | 137 | 9 181 |
| Serie nacional | 137 | 5 065 065 |

Después de la selección y la limpieza seguimos representando los 5 065 065 registros de la fuente. Tras la agregación, la suma del panel departamental y los desconocidos conserva ese mismo total:

5 055 884 + 9 181 = 5 065 065 registros.

Calculamos retención (%) = 100 × registros conservados / registros originales = 100 %. La diferencia de control es Δ = registros originales − registros reconstruidos = 0. La serie nacional es otra representación del total y no se añade a la suma anterior.

### Comprobación por mes

| Mes | Original | Panel | Desconocido | Diferencia |
| --- | --- | --- | --- | --- |
| 2015-01 | 32 402 | 32 342 | 60 | 0 |
| 2015-02 | 30 354 | 30 291 | 63 | 0 |
| 2023-12 | 31 858 | 31 807 | 51 | 0 |
| 2026-05 | 32 407 | 32 313 | 94 | 0 |

Comprobamos esta igualdad en los 137 meses, no solo en los ejemplos mostrados. Todos tienen diferencia cero. Además, una segunda lectura independiente de la fuente reprodujo cada conteo de territorio-mes, los desconocidos y el total nacional.

## 7. Cierre de la preparación

Obtuvimos un panel regular de 3 425 filas, una serie nacional y otra de domicilio desconocido, ambas de 137 meses. Las reglas de preparación conservan los 5 065 065 registros y la conciliación mensual tiene diferencia cero en todo el período.

| Comprobación | Resultado |
| --- | --- |
| Fuente y lectura | El contenido coincide con el corte analizado en la fase 2. |
| Limpieza | 402 incidencias estructurales interpretadas; sin exclusiones ni imputaciones. |
| Panel | 25 series y 137 meses, con una clave única por territorio-mes. |
| Integración | Catálogo y calendario sin claves duplicadas ni cruces que alteren el total. |
| Conservación | Diferencia cero en cada mes y retención total del 100 %. |
| Disponibilidad temporal | Historias hasta cada origen y objetivos separados de las entradas. |
| Continuidad | Datos preparados para implementar la referencia anual, ETS y SARIMA. |

Las ventanas separan la historia disponible en cada origen de los meses que se pronostican. El corte de mayo de 2026 determina la información de esta versión y permite reproducir el diseño temporal utilizado en las fases de modelado y evaluación.

La fase 4 utiliza estas historias para comparar los candidatos con 2024. La fase 5 toma los objetivos separados para medir el error de 2025 y del contraste parcial de 2026.

## Referencias

[1] Ministerio de Salud. Diccionario de Datos – CNV. Documento utilizado para interpretar año, mes, domicilio y características del registro. https://www.datosabiertos.gob.pe/sites/default/files/Diccionario%20de%20Datos%20-%20CNV.pdf

[2] Rojas Paucar, W. (2026). Metodología CRISP-DM. Universidad Nacional de Moquegua. Complemento: IBM SPSS Modeler CRISP-DM Guide, capítulo de preparación de datos. https://www.ibm.com/docs/en/SS3RA7_19.0.0/pdf/ModelerCRISPDM.pdf

[3] Hyndman, R. J., y Athanasopoulos, G. Forecasting: Principles and Practice, 3.ª ed. Capítulo 5, evaluación temporal de pronósticos. https://otexts.com/fpp3/toolbox.html

Preparación original: 30 de noviembre de 2026. Revisión y segunda preparación completa: 7 de diciembre de 2026. Fuente: corte CNV al 31 de mayo de 2026.
