# Fase 1. Comprensión del negocio

Maternidad adolescente en el Perú. Evolución departamental y pronóstico de nacidos vivos de madres de 10 a 19 años para 2026

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla · Data Mining · Universidad Nacional de Moquegua · 2026

## 1. Entender los objetivos del negocio

### 1.1. Organización y decisión

El Ministerio de Salud del Perú (MINSA) reúne en el Certificado de Nacido Vivo (CNV) información sobre los nacimientos registrados y el lugar de residencia de la madre. El proyecto toma como usuarios previstos a los equipos regionales de salud materna que revisan la programación de consejería y seguimiento posparto. En el mapa de procesos del MINSA, la gestión estratégica (PE01) y la gestión para la asignación de recursos en salud (PM02) ofrecen el contexto institucional para esta aplicación académica. [1, 2]

Proponemos una revisión al cierre de mayo. Un equipo regional podría comparar los nacimientos previstos para los siete meses restantes con el volumen que tomó como referencia al programar sus actividades. Si la diferencia es importante frente al error histórico local, tendría un motivo para revisar esa programación con los establecimientos de su territorio. El CNV aporta una medida del volumen de nacimientos. Para decidir cuántas atenciones ofrecer harían falta también datos de cobertura del servicio y de las madres atendidas.

### 1.2. Objetivo del negocio

Dar a cada equipo regional una estimación del volumen de nacimientos de madres adolescentes que aún cabe esperar en el año, para que pueda revisar oportunamente su programación de consejería y seguimiento posparto. El producto debe mostrar lo ya registrado, lo que falta por estimar y cuánto se ha equivocado el método en años anteriores.

## 2. Descripción del problema o necesidad del negocio

En el Perú, los nacidos vivos registrados de madres de 10 a 19 años disminuyeron de 47 265 en 2024 a 44 144 en 2025. Sin embargo, en cinco departamentos el número aumentó. En Ucayali pasó de 2 605 a 2 831. Un equipo que hubiera tomado el descenso nacional como guía habría esperado menos nacimientos en un territorio donde se registraron más. [3]

Al cierre de mayo, los equipos regionales conocen solo una parte de los nacimientos del año. Para revisar la programación de consejería y seguimiento posparto necesitan anticipar cuántos nacimientos de madres adolescentes cabe esperar en su territorio durante los meses restantes. ¿Con qué precisión se puede estimar, a partir de la historia mensual de cada departamento, cuántos se registrarán entre junio y diciembre y cuál será el total al cierre de 2026?

### 2.1. Definir el problema de minería de datos

Es un problema de pronóstico de series temporales. La variable objetivo mensual es el número de nacidos vivos registrados de madres que tenían entre 10 y 19 años cumplidos al parto, agrupados por mes de nacimiento y departamento de domicilio materno. Un parto múltiple puede generar varios registros. El extracto permite contar nacidos vivos, pero carece de un identificador con el que se puedan contar madres distintas. El domicilio ubica a la población residente y puede diferir del departamento donde ocurrió el parto. [2]

| Decisión de alcance | Aplicación |
| --- | --- |
| Población y territorio | 24 departamentos y el Callao. El domicilio desconocido se conserva por separado al conciliar el total nacional. |
| Edad materna | Describir por separado 10–14 y 15–19 años. Para el pronóstico territorial se reúnen ambos grupos en una serie de 10–19 años. |
| Historia y corte | El extracto cubre enero de 2015 a mayo de 2026. Se comparan años completos entre 2015 y 2025 y periodos equivalentes cuando interviene 2026. |
| Producto por territorio | Sumar a los registros de enero–mayo una estimación de junio–diciembre para obtener el cierre anual. Conservar ambos componentes visibles. |
| Pregunta de evaluación | Al simular el mismo corte en años ya cerrados, ¿se reduce el error frente a repetir los mismos siete meses del año anterior? |

### 2.2. Objetivos específicos y productos verificables

| Objetivo | Producto que permite comprobarlo |
| --- | --- |
| Describir cómo cambian los nacimientos de madres adolescentes por edad y lugar de residencia. | Panel mensual y comparación de años completos por territorio para 10–14, 15–19 y el total de 10–19 años. |
| Determinar qué estrategia anticipa mejor el volumen restante al cierre de mayo. | Comparación de ETS, SARIMA y REF_12 en los mismos territorios, cortes y horizontes. |
| Comunicar cuánto se espera al cierre y con qué margen de error histórico debe interpretarse. | Ficha territorial con registros a mayo, pronóstico de los siete meses restantes, cierre estimado y error retrospectivo. |

## 3. Establecer criterios de éxito

| Criterio | Cómo se verificará |
| --- | --- |
| Utilidad para la decisión | En un caso departamental, el lector debe poder identificar cuántos nacimientos se esperan después de mayo, compararlos con junio–diciembre del año anterior y reconocer si la diferencia es pequeña frente al error histórico local. |
| Precisión frente a la referencia | El WAPE conjunto de los siete meses pendientes debe ser menor que el de REF_12 en los 125 casos de prueba. Se publicarán también el MAE y los resultados por territorio y año para identificar dónde la referencia funciona mejor. |
| Integridad de los conteos | Cada mes debe conciliar la suma de 10–14 y 15–19 con 10–19, y la suma de los 25 territorios más el domicilio desconocido con el total nacional registrado. |
| Uso de la información disponible | En cada corte de mayo se ajustan y seleccionan candidatos únicamente con información disponible hasta ese mes según el extracto. Los valores posteriores se reservan para medir el error. |
| Entrega interpretable | Las 25 fichas o filas territoriales deben identificar la fecha de corte, el observado a mayo, lo previsto de junio a diciembre, el total anual estimado y el método elegido. |

### 3.1. Cómo se medirá el error

Cada prueba representa un territorio y un año. Se compara el total pronosticado de junio a diciembre con el total efectivamente registrado en esos siete meses. El MAE promedia el tamaño absoluto de esas diferencias y se expresa en nacimientos. El WAPE divide la suma de las diferencias absolutas por la suma de los nacimientos observados de junio a diciembre y se expresa en porcentaje. Como enero–mayo ya se conoce, el error absoluto del cierre anual coincide con el error absoluto de los meses pendientes.

El piloto ya permite juzgar la viabilidad técnica. En los cortes de mayo de 2021 a 2025, la estrategia territorial obtuvo un WAPE de 8,25 % y un MAE de 98,70 nacimientos, frente a 12,38 % y 148,14 con REF_12. Son resultados conjuntos de 25 territorios durante cinco años. El error del pronóstico de 2026 quedará pendiente hasta disponer del cierre observado. La utilidad para un equipo regional se plantea como criterio de la entrega académica y aún requiere contraste con usuarios. [4]

## 4. Planificar el proyecto

### 4.1. Metodología y selección de modelos

Se aplicará CRISP-DM en seis fases. Primero se define la decisión y el dato que puede sustentarse con el CNV. Después se estudia la fuente, se preparan las series y se entrenan los modelos. La evaluación reproduce decisiones pasadas de mayo. El despliegue presenta el resultado en una consulta territorial que el equipo pueda actualizar con un nuevo corte. [5]

| Método | Por qué se incluye y cómo se aplicará |
| --- | --- |
| REF_12 | Repite para cada mes pendiente el conteo de ese mismo mes del año anterior. Es una regla fácil de aplicar y el punto de comparación que los demás candidatos deben superar. |
| ETS | El suavizamiento exponencial actualiza el nivel de la serie y, según la configuración, incorpora tendencia y estacionalidad. Se comparan seis configuraciones sobre los conteos mensuales. |
| SARIMA | Utiliza la relación entre meses previos y errores anteriores. Sus términos estacionales permiten recoger relaciones que se repiten cada doce meses. Se comparan ocho configuraciones. |

La selección se hace por territorio. Para cada mayo se elige el candidato con la menor suma de errores absolutos del total junio–diciembre en los dos ejercicios anteriores. Solo se consideran ajustes válidos en ambos ejercicios y en el origen actual. REF_12 tiene prioridad en caso de empate. Por ejemplo, para probar 2021 se selecciona con los ejercicios de 2019 y 2020. Para emitir 2026 se selecciona con 2024 y 2025 y se ajusta hasta mayo de 2026. [4]

### 4.2. Equipo y calendario académico

Gersael Rojas Quijano asume la gestión del proyecto, la programación y la reproducción de resultados. Mayerling Dayana Pancca Ccalla es responsable del análisis, los controles de calidad y la interpretación territorial. Ambos revisan los hitos y preparan la sustentación. El cronograma conserva el periodo académico del 4 de noviembre al 4 de diciembre de 2026. Las fechas corresponden a la planificación.

| Fase | Fechas de 2026 | Trabajo y producto de cierre |
| --- | --- | --- |
| 1. Comprensión del negocio | 04–06 nov. | Acordar la decisión prevista, la población, los criterios y el plan. Entregar el informe y el cronograma. |
| 2. Comprensión de los datos | 09–11 nov. | Examinar edad, fechas y domicilio, comparar territorios y años y documentar cobertura y calidad del CNV. |
| 3. Preparación de los datos | 12–18 nov. | Filtrar edades, normalizar domicilio y fechas y conciliar el panel mensual. Preparar los cortes históricos de mayo. |
| 4. Modelado | 19–25 nov. | Ajustar las configuraciones, compararlas con REF_12 y guardar la selección por territorio y corte. |
| 5. Evaluación | 26–30 nov. | Medir el error para 2021–2025, examinar diferencias territoriales y contrastar los criterios de éxito. |
| 6. Despliegue | 01–04 dic. | Entregar la consulta territorial de 2026, un ejemplo de lectura, la guía de actualización y la sustentación. |

### 4.3. Riesgos y respuesta prevista

| Riesgo | Respuesta del proyecto |
| --- | --- |
| Confundir un año parcial con una caída de los nacimientos. | Comparar meses equivalentes y mostrar por separado lo observado y lo previsto. |
| Ocultar diferencias regionales detrás del resultado nacional. | Mostrar conteos y errores por territorio. Mantener visible el grupo con domicilio desconocido. |
| Interpretar un nacido vivo como una madre distinta o una atención realizada. | Explicitar la unidad de conteo en cada salida y presentar la consejería y el seguimiento como usos previstos. |
| Sobreinterpretar cambios pequeños o meses con registros tardíos. | Comparar el cambio con errores históricos y documentar el corte. El ejercicio retrospectivo usa un solo extracto y puede incluir registros incorporados después de los cortes históricos simulados. |

### 4.4. Cierre de la fase y continuidad

La fase entrega una pregunta verificable, un criterio de comparación y un plan con responsables. En la fase 2 se documentarán las variables del CNV, el volumen por grupo de edad y los cambios por territorio que sustentan el planteamiento. El anexo permite seguir las dependencias hasta la entrega final.

## Fuentes

[1] Ministerio de Salud del Perú. Mapa de Procesos Institucional, pp. 11, 12 y 15. [Documento institucional](../Datos/Documentacion/Mapa_Procesos_MINSA.pdf)

[2] Ministerio de Salud del Perú. Registros del Certificado de Nacido Vivo, extracto con corte al 31 de mayo de 2026. [Procedencia del archivo](../Datos/Originales/README.md) · [Diccionario del CNV](../Datos/Documentacion/Diccionario_oficial_CNV.pdf)

[3] Elaboración propia a partir del CNV. Suma de los doce meses por domicilio materno y grupo de edad en 2024 y 2025. [Panel mensual por edad y departamento](../Piloto_10_19/panel_mensual_por_edad.csv)

[4] Piloto del proyecto. [Configuraciones y selección](../Piloto_10_19/comparar_configuraciones.py) · [Métricas de prueba](../Piloto_10_19/metricas_ets_sarima.csv) · [Resultados territoriales](../Piloto_10_19/comparacion_ets_sarima.csv)

[5] Rojas Paucar, W. Metodología CRISP-DM. Material del curso Data Mining, Universidad Nacional de Moquegua. [Material del curso](../Datos/Documentacion/Metodologia_CRISP_DM.pdf)

## Anexo A. Cronograma de actividades

El cronograma de Microsoft Project contiene 30 actividades y seis hitos. La columna EDT identifica cada elemento de la estructura de desglose del trabajo. G corresponde a Gersael y M a Mayerling. Las predecesoras indican qué trabajo debe terminar antes de que comience la actividad.

[Microsoft Project](cronograma/Cronograma_final.mpp) · [Gantt en PDF](cronograma/Gantt_Planificacion_Servicios_MINSA.pdf) · [Cronograma XML](cronograma/Gantt_Planificacion_Servicios_MINSA.xml)

### 1. Comprensión del negocio

| EDT | Actividad o hito | Fechas | Equipo | Predecesoras |
| --- | --- | --- | --- | --- |
| 1.1 | Entender los objetivos del negocio | 04/11 | G | — |
| 1.2 | Definir el problema de minería de datos | 05/11 | G | 1.1 |
| 1.3 | Establecer criterios de éxito | 05/11 | M | 1.1 |
| 1.4 | Planificar el proyecto | 06/11 | G/M | 1.2, 1.3 |
| 1.5 | H1. Alcance, criterios y calendario definidos | 06/11 | G/M | 1.4 |

### 2. Comprensión de los datos

| EDT | Actividad o hito | Fechas | Equipo | Predecesoras |
| --- | --- | --- | --- | --- |
| 2.1 | Verificar la procedencia y el corte del CNV | 09/11 | G | 1.5 |
| 2.2 | Describir edad, fecha y domicilio materno | 09/11 | M | 1.5 |
| 2.3 | Explorar los grupos 10–14 y 15–19 por territorio | 10/11 | M | 2.1, 2.2 |
| 2.4 | Revisar fechas, edades y ubigeos | 11/11 | G/M | 2.2, 2.3 |
| 2.5 | H2. Fuente, cobertura y calidad descritas | 11/11 | G/M | 2.4 |

### 3. Preparación de los datos

| EDT | Actividad o hito | Fechas | Equipo | Predecesoras |
| --- | --- | --- | --- | --- |
| 3.1 | Seleccionar nacimientos de madres de 10 a 19 | 12/11 | G/M | 2.5 |
| 3.2 | Normalizar fechas y códigos territoriales | 13/11 | G | 3.1 |
| 3.3 | Agregar nacimientos por mes y grupo de edad | 16/11 | G | 3.2 |
| 3.4 | Conciliar territorios, grupos y total nacional | 17/11 | G/M | 3.3 |
| 3.5 | Preparar cortes de mayo sin datos futuros | 18/11 | G/M | 3.4 |
| 3.6 | H3. Panel y cortes verificados | 18/11 | G/M | 3.5 |

### 4. Modelado

| EDT | Actividad o hito | Fechas | Equipo | Predecesoras |
| --- | --- | --- | --- | --- |
| 4.1 | Implementar la referencia estacional REF_12 | 19/11 | G | 3.6 |
| 4.2 | Ajustar seis configuraciones ETS | 20/11–23/11 | G | 4.1 |
| 4.3 | Ajustar ocho configuraciones SARIMA | 20/11–23/11 | G | 4.1 |
| 4.4 | Comparar errores en los dos cortes anteriores | 24/11 | M | 4.2, 4.3 |
| 4.5 | Seleccionar configuración por territorio | 25/11 | G/M | 4.4 |
| 4.6 | Registrar parámetros y descartes | 24/11 | G | 4.2, 4.3 |
| 4.7 | H4. Selección temporal reproducible | 25/11 | G/M | 4.5, 4.6 |

### 5. Evaluación

| EDT | Actividad o hito | Fechas | Equipo | Predecesoras |
| --- | --- | --- | --- | --- |
| 5.1 | Evaluar cinco cierres de 2021 a 2025 | 26/11 | G/M | 4.7 |
| 5.2 | Medir errores en nacimientos y porcentajes | 27/11 | M | 5.1 |
| 5.3 | Examinar cambios y límites por territorio | 27/11 | M | 5.1 |
| 5.4 | Revisar criterios y utilidad para la decisión | 30/11 | G/M | 5.2, 5.3 |
| 5.5 | H5. Evaluación y alcance revisados | 30/11 | G/M | 5.4 |

### 6. Despliegue académico

| EDT | Actividad o hito | Fechas | Equipo | Predecesoras |
| --- | --- | --- | --- | --- |
| 6.1 | Emitir el pronóstico de cierre de 2026 | 01/12 | G | 5.5 |
| 6.2 | Preparar la consulta territorial | 02/12 | G | 6.1 |
| 6.3 | Interpretar un caso departamental | 03/12 | M | 6.2 |
| 6.4 | Redactar la guía de actualización | 02/12 | M | 6.1 |
| 6.5 | Verificar cifras y reproducción de la entrega | 03/12 | G | 6.2, 6.4 |
| 6.6 | Integrar el informe de las seis fases | 04/12 | G/M | 6.3, 6.5 |
| 6.7 | Preparar la sustentación del proyecto | 04/12 | G/M | 6.3, 6.5 |
| 6.8 | H6. Entrega académica y sustentación | 04/12 | G/M | 6.6, 6.7 |
