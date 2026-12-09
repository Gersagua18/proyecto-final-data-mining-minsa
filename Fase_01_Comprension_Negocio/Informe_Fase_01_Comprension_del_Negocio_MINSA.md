# Fase 1. Comprensión del negocio

PRONÓSTICO DEPARTAMENTAL DE NACIDOS VIVOS DE MADRES ADOLESCENTES DE 10 A 19 AÑOS EN EL PERÚ PARA 2026

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Revisión: 09/12/2026. Cronograma conservado: 04/11–04/12/2026.

## 1. Descripción del negocio

El Ministerio de Salud del Perú (MINSA) orienta la atención materno-neonatal y registra los nacimientos en el Certificado de Nacido Vivo (CNV). Vinculamos el proyecto con PE01, Gestión Estratégica y Presupuestal, y PM02, Gestión para la Asignación de Recursos en Salud. Nuestro aporte brinda en mayo una proyección departamental para identificar dónde reforzar la atención y el seguimiento adolescente.

## 2. Descripción del problema o necesidad del negocio

La maternidad en adolescentes de 10 a 19 años conlleva mayores riesgos obstétricos y neonatales, por lo que demanda control prenatal oportuno, atención segura del parto, consejería y seguimiento posparto en las redes regionales de salud pública. Aunque en el Perú los nacidos vivos registrados en este grupo etario disminuyeron de 47 265 en 2024 a 44 144 al cierre de 2025, dicho descenso nacional oculta comportamientos departamentales opuestos: mientras varias regiones redujeron sus registros, cinco departamentos aumentaron respecto del año previo, entre ellos Ucayali (de 2 605 a 2 831 nacimientos) y Loreto (de 4 590 a 4 659), incrementando su presión asistencial.

Tomar la reducción nacional como única referencia al revisar la programación anual lleva a subestimar personal, insumos y seguimiento precisamente en los territorios donde los partos adolescentes están creciendo o mantienen una proporción elevada. Al corte de mayo de 2026 solo se conocen los primeros cinco meses del año (18 809 nacimientos registrados) y los equipos regionales aún necesitan anticipar cuántos ocurrirán entre junio y diciembre para conocer cómo cerrará su departamento frente al volumen observado en 2025. Por ello analizamos las series mensuales del CNV desde enero de 2015 en los 24 departamentos y el Callao según el domicilio materno, conservando por separado los subgrupos de 10–14 y 15–19 años para examinarlos y presentarlos también de manera desagregada cuando la evaluación territorial lo requiera.

Problema general: ¿Cuántos nacimientos de madres adolescentes de 10 a 19 años se esperan en cada departamento del Perú al cierre de 2026 y qué territorios prevén un aumento respecto de 2025 que amerite evaluar con mayor detalle las necesidades de atención materno-neonatal?

## 2.1. Objetivo general

Estimar cuántos nacimientos de madres adolescentes de 10 a 19 años se esperan en cada departamento del Perú al cierre de 2026 e identificar qué territorios prevén un aumento o concentración respecto de 2025, conservando el desglose de 10–14 y 15–19 años para apoyar la evaluación regional de las necesidades de atención materno-neonatal del MINSA.

### 2.2. Objetivos específicos

| Objetivo | Producto verificable |
| --- | --- |
| Analizar la evolución territorial de los nacimientos adolescentes conservando los grupos de 10–14 y 15–19 años. | Diccionario y diagnóstico de calidad del CNV, reglas de limpieza, panel mensual de 137 meses con series separadas para 10–14, 15–19 y el total de 10–19 años. |
| Proyectar el volumen restante de junio a diciembre en cada departamento validando los modelos en cortes previos. | Selección territorial entre ETS, SARIMA y REF_12 con los dos cortes previos de mayo y evaluación retrospectiva 2021–2025 (125 casos) con MAE y WAPE. |
| Identificar los territorios con aumento previsto en 2026 frente a 2025 para orientar la revisión de necesidades. | Consulta departamental con observado enero–mayo, pronóstico junio–diciembre, variación esperada frente a 2025, desglose etario, caso regional y guía de actualización. |

Para respaldar la identificación territorial validamos que el pronóstico mejore el WAPE conjunto de junio a diciembre en los 25 ámbitos frente a REF_12 (8,25 % frente a 12,38 % en el piloto 2021–2025). Durante el desarrollo y la presentación se mantienen disponibles los conteos separados de 10–14 y 15–19 años, así como el domicilio desconocido para conciliar el total nacional.

## 3. Metodología y técnicas de modelado

Organizamos el trabajo con CRISP-DM porque permite conectar la necesidad de planificación materno-neonatal con el estudio del CNV, la preparación del panel adolescente por grupos de edad, la construcción de modelos de pronóstico y la identificación de territorios con aumento previsto. Cada fase entrega un producto verificable para la siguiente y permite revisar decisiones cuando surge alguna dificultad. ETS y SARIMA son las técnicas estadísticas que comparamos dentro de este proceso.

### 3.1. Justificación y funcionamiento de ETS

ETS representa una serie temporal mediante componentes de nivel, tendencia, estacionalidad y error. Actualiza sus estados con suavizamiento exponencial, asignando mayor peso a las observaciones recientes. Lo elegimos porque ofrece una descripción interpretable de la evolución mensual de nacimientos adolescentes y permite proyectar los siete meses restantes del año. Comparamos seis configuraciones con período anual de doce meses; las formas multiplicativas exigen conteos positivos y la validación histórica define cuál se adapta mejor a cada departamento.

### 3.2. Justificación y funcionamiento de SARIMA

SARIMA relaciona el conteo mensual con sus valores pasados y errores anteriores, incorporando diferencias ordinarias o estacionales cuando la serie lo requiere. En la notación (p,d,q)(P,D,Q)12, los órdenes describen esas dependencias temporales y el ciclo anual de doce meses. Lo utilizamos para contrastar un enfoque autorregresivo y de medias móviles frente a los componentes de ETS, comparando ocho configuraciones ajustadas únicamente con la información disponible hasta cada corte de mayo.

### 3.3. Referencia y regla de comparación

La referencia anual REF_12 repite para junio–diciembre los conteos observados en esos mismos siete meses del año anterior. Para cada territorio y corte de mayo comparamos las seis configuraciones ETS, las ocho SARIMA y REF_12, eligiendo el candidato con menor suma de errores absolutos del total junio–diciembre en los dos ejercicios previos. Solo participan candidatos con ajuste válido en ambos cortes previos y en el origen actual; en caso de empate o fallo de ajuste aplicamos REF_12. Así, para evaluar 2021 seleccionamos con 2019 y 2020, y para emitir 2026 seleccionamos con 2024 y 2025 ajustando hasta mayo de 2026.

## 4. Plan de aplicación del modelo CRISP-DM

El plan organiza las seis fases de CRISP-DM alrededor de nuestro problema general: estimar cuántos nacimientos de madres adolescentes cerrarán 2026 en cada departamento e identificar qué territorios prevén aumentos frente a 2025 que requieran evaluar con mayor detalle las necesidades de atención materno-neonatal.

La tabla resume el trabajo y los productos de cada fase. Conservamos las fechas previstas del cronograma original.

| Fase y período previsto de 2026 | Trabajo del proyecto | Responsables | Producto |
| --- | --- | --- | --- |
| 4.1. Comprensión del negocio<br>04–06/11 | Delimitar la decisión regional en mayo, la población de 10–19 años, la unidad departamento-mes y los criterios vinculados con PE01 y PM02. | Gersael coordina; Mayerling delimita el análisis. Ambos revisamos. | Problema y objetivos delimitados, criterios de éxito y plan de trabajo. |
| 4.2. Comprensión de los datos<br>09–11/11 | Verificar la procedencia y el corte del CNV; describir edad, fechas y domicilio; explorar 10–14 y 15–19 por territorio y diagnosticar calidad. | Mayerling analiza; Gersael comprueba la lectura y el corte. | Diccionario, descripción, exploración por grupo etario y reporte de calidad. |
| 4.3. Preparación de los datos<br>12–18/11 | Filtrar madres de 10 a 19 años, normalizar fechas y códigos territoriales, construir el panel mensual, conciliar totales y preparar cortes de mayo. | Gersael programa; Mayerling revisa las reglas y la conciliación. | Panel mensual por edad, reporte de limpieza y cortes históricos sin fuga. |
| 4.4. Modelado<br>19–25/11 | Implementar REF_12, ajustar seis configuraciones ETS y ocho SARIMA, comparar errores en los dos cortes previos y fijar la selección territorial. | Gersael programa; Mayerling compara. Ambos seleccionamos. | Modelos ajustados, registro de parámetros y selección reproducible. |
| 4.5. Evaluación<br>26–30/11 | Evaluar los cinco cierres de 2021 a 2025 (125 casos), medir MAE y WAPE de junio–diciembre, examinar límites territoriales y revisar criterios. | Mayerling interpreta; Gersael verifica la ejecución. Ambos concluimos. | Métricas retrospectivas 2021–2025, análisis territorial y límites de uso. |
| 4.6. Despliegue<br>01–04/12 | Emitir el pronóstico de cierre de 2026 desde mayo, preparar la consulta territorial, desarrollar un caso departamental, guía y sustentación. | Gersael implementa; Mayerling interpreta y redacta la guía. Ambos entregamos. | Consulta territorial 2026, guía de actualización, informe final y sustentación. |

El diseño temporal abarca años completos de 2015 a 2025 y el corte a mayo de 2026. En cada mayo de prueba (2021–2025) seleccionamos la configuración por territorio con los dos cortes previos y medimos el error sobre junio–diciembre observados. Para 2026 combinamos los 18 809 registros de enero–mayo con el pronóstico de junio–diciembre para estimar el cierre anual por territorio.

## 4.7. Organización y roles

Gersael se encarga de la gestión y la programación; Mayerling, del análisis de datos. Ambos participan en la interpretación territorial de resultados y en la preparación de las conclusiones y la entrega final.

| Integrante | Rol | Responsabilidades |
| --- | --- | --- |
| Gersael Rojas Quijano | Gestor del proyecto | Coordinar alcance, objetivos, calendario, riesgos y entregas; mantener la coherencia entre el informe y Project. |
| Gersael Rojas Quijano | Programador de datos y modelos | Implementar filtrado de 10–19 años, panel mensual, cortes de mayo, REF_12, ETS, SARIMA y consulta territorial; comprobar reproducción. |
| Mayerling Dayana Pancca Ccalla | Analista de datos | Elaborar diccionario, exploración de 10–14 y 15–19 años y control de calidad; comparar errores territoriales, interpretar un caso y redactar la guía. |
| Ambos integrantes | Revisión conjunta | Acordar criterios y regla de selección; verificar conciliación de conteos, conclusiones, informe final y sustentación. |

### Criterios de aceptación del proyecto

| Dimensión | Criterio que utilizaremos |
| --- | --- |
| Comprensión y preparación | Completaremos el diccionario y el diagnóstico de calidad del CNV. Conciliaremos cada mes para que 10–14 más 15–19 iguale 10–19 y los 25 territorios más domicilio desconocido igualen el total nacional. |
| Precisión | Comprobaremos que el WAPE conjunto de junio–diciembre sea menor que el de REF_12 en los 125 casos de prueba (2021–2025). Publicaremos también el MAE y el detalle por territorio y año. |
| Uso temporal e interpretación | Ajustaremos y seleccionaremos modelos en cada corte de mayo únicamente con datos hasta ese mes, aclarando que la unidad es nacido vivo registrado por domicilio materno y no madres únicas. |
| Entrega | Presentaremos por territorio la fecha de corte, el observado enero–mayo, el pronóstico junio–diciembre, el cierre anual estimado, el método elegido, un caso departamental y la guía de actualización. |

## 4.8. Cronograma (continuación)

Organizamos el proyecto en 30 actividades y seis hitos, del 4 de noviembre al 4 de diciembre de 2026. Trabajaremos de lunes a viernes durante 23 días laborables. G corresponde a Gersael, M a Mayerling y G/M a las actividades compartidas.

El plan contempla tareas en paralelo. Gersael distribuye su dedicación entre los ajustes ETS y SARIMA; Mayerling, entre la medición de errores y el examen territorial. Los hitos reúnen los productos de cada fase antes de continuar.

### Detalle de actividades: fases 1, 2 y 3

| EDT | Actividad | Inicio–fin | Resp. | Predecesoras |
| --- | --- | --- | --- | --- |
| 1.1 | Entender los objetivos del negocio | 04/11 | G | — |
| 1.2 | Definir el problema de minería de datos | 05/11 | G | 1.1 |
| 1.3 | Establecer criterios de éxito | 05/11 | M | 1.1 |
| 1.4 | Planificar el proyecto | 06/11 | G/M | 1.2, 1.3 |
| 1.5 / H1 | H1. Alcance, criterios y calendario definidos | 06/11 | Hito | 1.4 |
| 2.1 | Verificar la procedencia y el corte del CNV | 09/11 | G | 1.5 |
| 2.2 | Describir edad, fecha y domicilio materno | 09/11 | M | 1.5 |
| 2.3 | Explorar los grupos 10–14 y 15–19 por territorio | 10/11 | M | 2.1, 2.2 |
| 2.4 | Revisar fechas, edades y ubigeos | 11/11 | G/M | 2.2, 2.3 |
| 2.5 / H2 | H2. Fuente, cobertura y calidad descritas | 11/11 | Hito | 2.4 |
| 3.1 | Seleccionar nacimientos de madres de 10 a 19 | 12/11 | G/M | 2.5 |
| 3.2 | Normalizar fechas y códigos territoriales | 13/11 | G | 3.1 |
| 3.3 | Agregar nacimientos por mes y grupo de edad | 16/11 | G | 3.2 |
| 3.4 | Conciliar territorios, grupos y total nacional | 17/11 | G/M | 3.3 |
| 3.5 | Preparar cortes de mayo sin datos futuros | 18/11 | G/M | 3.4 |
| 3.6 / H3 | H3. Panel y cortes verificados | 18/11 | Hito | 3.5 |

## 4.8. Cronograma (continuación)

### Detalle de actividades: fases 4, 5 y 6

| EDT | Actividad | Inicio–fin | Resp. | Predecesoras |
| --- | --- | --- | --- | --- |
| 4.1 | Implementar la referencia estacional REF_12 | 19/11 | G | 3.6 |
| 4.2 | Ajustar seis configuraciones ETS | 20/11–23/11 | G | 4.1 |
| 4.3 | Ajustar ocho configuraciones SARIMA | 20/11–23/11 | G | 4.1 |
| 4.4 | Comparar errores en los dos cortes anteriores | 24/11 | M | 4.2, 4.3 |
| 4.5 | Seleccionar configuración por territorio | 25/11 | G/M | 4.4 |
| 4.6 | Registrar parámetros y descartes | 24/11 | G | 4.2, 4.3 |
| 4.7 / H4 | H4. Selección temporal reproducible | 25/11 | Hito | 4.5, 4.6 |
| 5.1 | Evaluar cinco cierres de 2021 a 2025 | 26/11 | G/M | 4.7 |
| 5.2 | Medir errores en nacimientos y porcentajes | 27/11 | M | 5.1 |
| 5.3 | Examinar cambios y límites por territorio | 27/11 | M | 5.1 |
| 5.4 | Revisar criterios y utilidad para la decisión | 30/11 | G/M | 5.2, 5.3 |
| 5.5 / H5 | H5. Evaluación y alcance revisados | 30/11 | Hito | 5.4 |
| 6.1 | Emitir el pronóstico de cierre de 2026 | 01/12 | G | 5.5 |
| 6.2 | Preparar la consulta territorial | 02/12 | G | 6.1 |
| 6.3 | Interpretar un caso departamental | 03/12 | M | 6.2 |
| 6.4 | Redactar la guía de actualización | 02/12 | M | 6.1 |
| 6.5 | Verificar cifras y reproducción de la entrega | 03/12 | G | 6.2, 6.4 |
| 6.6 | Integrar el informe de las seis fases | 04/12 | G/M | 6.3, 6.5 |
| 6.7 | Preparar la sustentación del proyecto | 04/12 | G/M | 6.3, 6.5 |
| 6.8 / H6 | H6. Entrega académica y sustentación | 04/12 | Hito | 6.6, 6.7 |

Las predecesoras indican qué actividades deben terminar antes de comenzar la siguiente. Los hitos marcan el cierre de cada fase. Si encontramos un problema de calidad o un resultado que requiera cambios, revisaremos la fase correspondiente y ajustaremos el plan.

## 4.9. Cierre de la fase 1 y continuidad

Definimos una pregunta de pronóstico sobre maternidad adolescente, objetivos verificables y un plan que conecta la preparación de los conteos de 10 a 19 años con la evaluación retrospectiva en cortes de mayo y la consulta territorial de 2026. Los roles y criterios se mantienen durante las seis fases.

La comprensión de los datos desarrollará este planteamiento mediante la verificación de la fuente CNV, el diccionario de variables, la exploración de los grupos de 10–14 y 15–19 años por departamento y el diagnóstico de calidad.

## Anexo A. Diagrama de Gantt

Presentamos el resumen por fases y el detalle de las actividades, con sus fechas, dependencias e hitos.

[Cronograma XML para Microsoft Project](cronograma/Gantt_Planificacion_Servicios_MINSA.xml)

[Gantt en PDF](cronograma/Gantt_Planificacion_Servicios_MINSA.pdf)
