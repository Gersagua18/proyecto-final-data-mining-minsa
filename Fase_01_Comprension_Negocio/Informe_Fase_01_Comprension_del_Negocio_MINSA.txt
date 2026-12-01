# Fase 1. Comprensión del negocio

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Revisión: 30/11/2026. Cronograma conservado: 04/11–04/12/2026.

## 1. Descripción del negocio

El Ministerio de Salud del Perú (MINSA) orienta las políticas y las intervenciones del sector salud. En el mapa de procesos utilizado en el proyecto, PM02, Gestión para la Asignación de Recursos en Salud, comprende recursos humanos, productos sanitarios, infraestructura y mecanismos financieros; PE01, Gestión Estratégica y Presupuestal, incorpora el planeamiento, el presupuesto y la información para la toma de decisiones. Con este proyecto proponemos un pronóstico territorial para apoyar la planificación de servicios materno-neonatales vinculada con estos procesos. [1]

## 2. Descripción del problema o necesidad del negocio

La planificación territorial de servicios materno-neonatales requiere anticipar  
el volumen de nacimientos y reconocer sus variaciones mensuales entre territorios.  
El CNV permite estudiar los nacidos vivos registrados según el domicilio materno,  
con información histórica que puede organizarse en series mensuales por departamento.  
Estas series aportan una referencia de volumen para la programación de servicios,  
aunque el domicilio materno no determina el establecimiento donde ocurrió la atención.  
El problema del proyecto es estimar con qué precisión puede anticiparse ese volumen  
a seis meses, considerando la evolución temporal y los posibles patrones anuales.  
Compararemos ETS y SARIMA con la repetición del mismo mes del año anterior,  
para determinar si ofrecen una mejora predictiva sobre esa referencia estacional.  
La unidad de análisis será el departamento-mes y el ámbito geográfico será el Perú;  
el resultado de interés será el número mensual de nacidos vivos registrados.  
Utilizaremos el corte del CNV de mayo de 2026, con antecedentes desde 2015,  
y evaluaremos 2025 después de seleccionar las configuraciones con datos hasta 2024.  
Los meses de enero a mayo de 2026 servirán como contraste posterior y parcial.  
El pronóstico apoyará la planificación; estimar presupuesto exigirá otros datos.  
¿Qué precisión alcanzan los modelos ETS y SARIMA, frente a una referencia  
estacional anual, al pronosticar a seis meses los nacidos vivos registrados  
por departamento de domicilio materno del Perú durante 2025, tras seleccionar  
sus configuraciones con el historial del CNV de enero de 2015 a diciembre de 2024?

## 3. Selección del modelo DM

Adoptamos CRISP-DM como metodología para organizar el proyecto, porque relaciona la necesidad de planificación con la comprensión y preparación de datos, el modelado, la evaluación y la entrega de una solución. Sus seis fases permiten revisar decisiones cuando aparecen problemas de calidad o resultados insuficientes. La metodología nos permitirá relacionar cada fase con nuestros objetivos y comprobar sus resultados; con los modelos estadísticos obtendremos los pronósticos. Su elección responde al carácter aplicado del problema y a la necesidad de mantener coherencia entre la pregunta, los datos y el uso previsto. [2, 3]

### 3.1. Justificación y funcionamiento de ETS

ETS representa la serie mediante componentes de error, nivel, tendencia y estacionalidad. Actualiza los estados de nivel, tendencia y estacionalidad a medida que incorpora observaciones, mediante suavizamiento que reduce el peso de la información más antigua. Lo elegimos como candidato porque permite representar cambios de nivel, tendencias y un posible patrón anual con una estructura interpretable. En las series mensuales consideraremos un período de doce meses; elegiremos las formas aditivas o multiplicativas según la historia de entrenamiento y la validación. Las componentes multiplicativas requieren datos positivos. El ajuste permitirá obtener pronósticos e intervalos de predicción, sin suponer que su precisión ya está demostrada. [4]

### 3.2. Justificación y funcionamiento de SARIMA

SARIMA combina relaciones autorregresivas, diferencias y promedios móviles, tanto ordinarios como estacionales. Su notación (p,d,q)(P,D,Q)12 expresa los órdenes de dependencia temporal y las diferencias utilizadas para tratar cambios de nivel y estacionalidad. Se justifica porque puede representar asociaciones entre observaciones cercanas y entre meses separados por un año. Examinaremos las diferencias necesarias, la autocorrelación y los residuos y buscaremos los órdenes dentro de un conjunto acotado. Así compararemos una explicación basada en dependencias temporales con la estructura de componentes de ETS. Utilizaremos el método sin variables externas que no estén disponibles al origen del pronóstico. [5]

### 3.3. Referencia y regla de comparación

La referencia estacional repetirá el conteo del mismo mes del año anterior. Compararemos ETS y SARIMA por departamento utilizando las mismas ventanas de validación de 2024. Elegiremos un candidato únicamente si mejora el WAPE de la referencia; ante empate, preferiremos menor MAE y luego menor complejidad. Si ningún candidato mejora o el ajuste no resulta válido, conservaremos la referencia. Fijaremos las configuraciones antes de evaluar 2025.

## 4. Plan de aplicación del modelo CRISP-DM

Aplicaremos CRISP-DM para pronosticar a seis meses los nacidos vivos registrados por departamento de domicilio materno del Perú. Compararemos ETS y SARIMA con una referencia estacional y evaluaremos su precisión durante 2025, como apoyo a la planificación materno-neonatal.

Organizaremos el trabajo en las seis fases siguientes, desde la definición del problema hasta la presentación y actualización de los pronósticos.

| Fase y período de 2026 | Trabajo que realizaremos | Responsables | Resultado esperado |
| --- | --- | --- | --- |
| 4.1. Comprensión del negocio
04–06/11 | Definiremos el problema, los objetivos, los usuarios y el alcance del pronóstico. Estableceremos la unidad departamento-mes, el horizonte de seis meses y los criterios de éxito vinculados con PM02 y PE01. | Gersael coordina; Mayerling delimita el análisis. Ambos revisamos. | Problema y objetivos delimitados, criterios de éxito y plan de trabajo. |
| 4.2. Comprensión de los datos
09–11/11 | Revisaremos el CNV y su diccionario; describiremos las variables, el volumen y la cobertura. Exploraremos la evolución mensual y territorial y diagnosticaremos la calidad antes de aplicar la limpieza. | Mayerling analiza; Gersael comprueba la lectura y el volumen. | Diccionario, descripción, exploración gráfica y reporte de calidad. |
| 4.3. Preparación de los datos
12–18/11 | Seleccionaremos los campos necesarios, limpiaremos los registros, construiremos los conteos mensuales, integraremos calendario y catálogo territorial y formatearemos las series. Conciliaremos los totales y separaremos los períodos de análisis. | Gersael programa; Mayerling revisa las reglas y la conciliación. | Panel mensual, reporte de limpieza y particiones temporales. |
| 4.4. Modelado
19–25/11 | Construiremos la referencia anual y ajustaremos ETS y SARIMA. Compararemos sus errores en la validación de 2024, revisaremos los residuos y seleccionaremos una configuración por territorio antes de utilizar la prueba. | Gersael programa; Mayerling compara. Ambos seleccionamos. | Modelos ajustados, parámetros y selección justificada. |
| 4.5. Evaluación
26–30/11 | Evaluaremos las configuraciones elegidas en los dos semestres de 2025 con MAE y WAPE. Revisaremos errores e intervalos por territorio y horizonte y contrastaremos enero–mayo de 2026 como período parcial. | Mayerling interpreta; Gersael verifica la ejecución. Ambos concluimos. | Resultados de prueba, análisis de incertidumbre y límites de uso. |
| 4.6. Despliegue académico
01–04/12 | Presentaremos el histórico y los pronósticos en un tablero, elaboraremos un escenario territorial y redactaremos el manual de actualización. Revisaremos la coherencia de los resultados y prepararemos el informe final y la sustentación. | Gersael implementa; Mayerling interpreta y prepara el manual. Ambos entregamos. | Prototipo académico, manual, informe y sustentación. |

Entrenaremos inicialmente con 2015–2023, seleccionaremos las configuraciones con 2024 y evaluaremos con 2025. Enero–mayo de 2026 será un contraste parcial. Si no encontramos una mejora válida en la validación, mantendremos la referencia anual.

## 4.7. Organización y roles

Distribuiremos las responsabilidades de acuerdo con los siguientes roles. Gersael asumirá la gestión y la programación; Mayerling se encargará del análisis de datos. Revisaremos juntos las decisiones de selección, las conclusiones y la entrega final.

| Integrante | Rol | Responsabilidades |
| --- | --- | --- |
| Gersael Rojas Quijano | Gestor del proyecto | Coordinar alcance, objetivos, calendario, riesgos y entregas; mantener la coherencia entre documento y Project. |
| Gersael Rojas Quijano | Programador de datos y modelos | Implementar lectura y preparación, referencia, ETS, SARIMA y tablero; registrar parámetros y comprobar reproducción. |
| Mayerling Dayana Pancca Ccalla | Analista de datos | Elaborar diccionario, descripción y exploración; revisar calidad y reglas; comparar modelos, interpretar errores, intervalos y escenarios; redactar el manual. |
| Ambos integrantes | Revisión conjunta | Acordar criterios y selección; revisar conciliación, conclusiones, informe final y sustentación. |

### Criterios de aceptación del proyecto

| Dimensión | Criterio que utilizaremos |
| --- | --- |
| Comprensión y preparación | Completaremos el diccionario y el diagnóstico de calidad. Justificaremos las transformaciones y conciliaremos los totales, conservando los territorios desconocidos. |
| Precisión | Comprobaremos si el WAPE conjunto de prueba mejora el de la referencia. Presentaremos también MAE y los resultados por departamento. |
| Incertidumbre | Documentaremos la construcción de los intervalos nominales del 95 % y mediremos su cobertura y amplitud. |
| Entrega | Presentaremos el histórico y el pronóstico con su territorio y origen, un ejemplo de interpretación y el manual de actualización. |

## 4.8. Cronograma (continuación)

Organizamos el proyecto en 30 actividades y seis hitos, del 4 de noviembre al 4 de diciembre de 2026. Trabajaremos de lunes a viernes durante 23 días laborables. G corresponde a Gersael, M a Mayerling y G/M a las actividades compartidas.

Al cerrar cada fase revisaremos sus resultados antes de continuar. Para las tareas simultáneas distribuiremos la dedicación de cada integrante: Gersael compartirá su tiempo entre ETS y SARIMA; Mayerling, entre el análisis de intervalos y el contraste parcial. El último día prepararemos conjuntamente el informe y la sustentación.

### Detalle de actividades: fases 1, 2 y 3

| EDT | Actividad | Inicio–fin | Resp. | Predecesoras |
| --- | --- | --- | --- | --- |
| 1.1 | Revisar el contexto institucional y las fuentes | 04/11 | G | — |
| 1.2 | Formular el problema y los objetivos del proyecto | 05/11 | G | 1.1 |
| 1.3 | Delimitar la unidad, el territorio y el horizonte | 05/11 | M | 1.1 |
| 1.4 | Acordar criterios, responsabilidades y plan | 06/11 | G/M | 1.2, 1.3 |
| 1.5 / H1 | H1. Alcance y criterios documentados | 06/11 | Hito | 1.4 |
| 2.1 | Recopilar el CNV y comprobar su estructura | 09/11 | G | 1.5 |
| 2.2 | Describir variables y elaborar el diccionario | 09/11 | M | 1.5 |
| 2.3 | Explorar la evolución mensual y territorial | 10/11 | M | 2.1, 2.2 |
| 2.4 | Diagnosticar la calidad y el volumen inicial | 11/11 | G/M | 2.2, 2.3 |
| 2.5 / H2 | H2. Calidad y cobertura documentadas | 11/11 | Hito | 2.4 |
| 3.1 | Seleccionar datos y justificar su utilización | 12/11 | G/M | 2.5 |
| 3.2 | Limpiar y documentar las correcciones | 13/11 | G | 3.1 |
| 3.3 | Construir los conteos mensuales | 16/11 | G | 3.2 |
| 3.4 | Integrar calendario y catálogo territorial | 17/11 | G/M | 3.3 |
| 3.5 | Formatear y separar los conjuntos temporales | 18/11 | G/M | 3.4 |
| 3.6 / H3 | H3. Series y particiones reproducibles | 18/11 | Hito | 3.5 |

## 4.8. Cronograma (continuación)

### Detalle de actividades: fases 4, 5 y 6

| EDT | Actividad | Inicio–fin | Resp. | Predecesoras |
| --- | --- | --- | --- | --- |
| 4.1 | Definir pruebas e implementar referencia anual | 19/11 | G | 3.6 |
| 4.2 | Implementar y ajustar candidatos ETS | 20/11–23/11 | G | 4.1 |
| 4.3 | Implementar y ajustar candidatos SARIMA | 20/11–23/11 | G | 4.1 |
| 4.4 | Comparar pronósticos en la validación de 2024 | 24/11 | M | 4.2, 4.3 |
| 4.5 | Seleccionar modelos y fijar las decisiones | 25/11 | G/M | 4.4 |
| 4.6 | Documentar parámetros y preparar los modelos | 24/11 | G | 4.2, 4.3 |
| 4.7 / H4 | H4. Configuración seleccionada con validación | 25/11 | Hito | 4.5, 4.6 |
| 5.1 | Evaluar las configuraciones sobre la prueba 2025 | 26/11 | G/M | 4.7 |
| 5.2 | Analizar intervalos y errores por territorio | 27/11 | M | 5.1 |
| 5.3 | Contrastar 2026 parcial y valorar el uso previsto | 27/11 | M | 5.1 |
| 5.4 | Revisar resultados y decidir la continuidad | 30/11 | G/M | 5.2, 5.3 |
| 5.5 / H5 | H5. Evaluación y límites documentados | 30/11 | Hito | 5.4 |
| 6.1 | Actualizar modelos y generar la demostración | 01/12 | G | 5.5 |
| 6.2 | Implementar el tablero de consulta | 02/12 | G | 6.1 |
| 6.3 | Elaborar un escenario territorial de uso | 03/12 | M | 6.2 |
| 6.4 | Redactar el manual de actualización y seguimiento | 02/12 | M | 6.1 |
| 6.5 | Comprobar la coherencia y reproducción de la entrega | 03/12 | G | 6.2, 6.4 |
| 6.6 | Integrar y revisar el informe de las seis fases | 04/12 | G/M | 6.3, 6.5 |
| 6.7 | Preparar la sustentación y la entrega | 04/12 | G/M | 6.3, 6.5 |
| 6.8 / H6 | H6. Entrega y sustentación del proyecto | 04/12 | Hito | 6.6, 6.7 |

Las predecesoras indican qué actividades deben terminar antes de comenzar la siguiente. Los hitos marcan el cierre de cada fase. Si encontramos un problema de calidad o un resultado que requiera cambios, revisaremos la fase correspondiente y ajustaremos el plan.

## 4.9. Cierre de la fase 1 y continuidad

En esta fase definimos el problema, los objetivos, la metodología y la justificación de ETS y SARIMA. También acordamos el alcance, las responsabilidades y el plan de trabajo para desarrollar las seis fases.

Continuaremos con la comprensión de los datos: comprobaremos la fuente y elaboraremos el diccionario, la descripción, la exploración gráfica y el diagnóstico de calidad. Estos resultados orientarán las decisiones de preparación y modelado.

## Referencias

[1] Ministerio de Salud. Mapa de Procesos Institucional, documento proporcionado al proyecto. Inventario y descripción de PE01 y PM02: páginas físicas 11, 12 y 15.

[2] Rojas Paucar, W. (2026). Metodología CRISP-DM. Material del curso Data Mining, Universidad Nacional de Moquegua. La consigna solicita propósito, tareas y rol del algoritmo en cada fase.

[3] IBM. IBM SPSS Modeler CRISP-DM Guide. https://www.ibm.com/docs/en/SS3RA7_19.0.0/pdf/ModelerCRISPDM.pdf

[4] Hyndman, R. J., y Athanasopoulos, G. Forecasting: Principles and Practice, 3.ª ed. Capítulo 8, Exponential smoothing. https://otexts.com/fpp3/exponential-smoothing.html

[5] Hyndman, R. J., y Athanasopoulos, G. Forecasting: Principles and Practice, 3.ª ed. Capítulo 9, ARIMA models. https://otexts.com/fpp3/arima.html

[6] Ministerio de Salud. Registros de nacidos vivos en el Perú, 2026. Recurso utilizado: DATOS_ABIERTOS_CNV_31052026.CSV; corte mayo de 2026. https://www.datosabiertos.gob.pe/dataset/registros-de-nacidos-vivos-en-el-per%C3%BA-2026

[7] Ministerio de Salud. Diccionario de Datos – CNV. Copia disponible en los antecedentes del proyecto. https://www.datosabiertos.gob.pe/sites/default/files/Diccionario%20de%20Datos%20-%20CNV.pdf

[8] UNIR Perú. El problema de investigación: características y ejemplos. https://peru.unir.net/revista/derecho/problema-investigacion/

Consulta metodológica: 30 de noviembre de 2026. Para la fuente CNV y su diccionario se utiliza la versión local del proyecto; no se afirma haber descargado un corte nuevo. La delimitación del apartado 2 considera variable, unidad, territorio y período de evaluación.

## Anexo A. Diagrama de Gantt

Presentamos el resumen por fases y el detalle de las actividades, con sus fechas, dependencias e hitos.

[Cronograma XML para Microsoft Project](cronograma/Gantt_Planificacion_Servicios_MINSA.xml)

[Gantt en PDF](cronograma/Gantt_Planificacion_Servicios_MINSA.pdf)
