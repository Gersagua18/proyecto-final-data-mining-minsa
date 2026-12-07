# Fase 1. Comprensión del negocio

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Revisión: 07/12/2026. Cronograma conservado: 04/11–04/12/2026.

## 1. Descripción del negocio

El Ministerio de Salud del Perú (MINSA) orienta las políticas y las intervenciones del sector salud. Vinculamos el proyecto con PM02, Gestión para la Asignación de Recursos en Salud, y PE01, Gestión Estratégica y Presupuestal. Estos procesos relacionan la planificación con el personal, los insumos, la infraestructura y el financiamiento. Nuestro aporte consiste en anticipar la evolución territorial de los nacimientos registrados para contar con una referencia cuantitativa al programar los servicios materno-neonatales. [1]

## 2. Descripción del problema o necesidad del negocio

Planificar los servicios materno-neonatales requiere anticipar cuántos  
nacimientos registrados se esperan en cada territorio y en qué meses.  
Esta información ayuda a organizar personal, insumos, capacidad de atención  
y presupuesto según la evolución prevista de las necesidades.  
Tomar como referencia un solo promedio puede ocultar diferencias mensuales  
y territoriales relevantes para programar esos recursos.  
Por ello estudiamos cómo obtener estimaciones a seis meses que representen  
los cambios de nivel, la tendencia y la posible estacionalidad de los registros.  
Trabajamos con los 24 departamentos y Callao, definidos por domicilio materno,  
y usamos el conteo mensual de nacidos vivos registrados como variable objetivo.  
La fuente es el CNV de enero de 2015 a mayo de 2026.  
Comparamos ETS y SARIMA con el conteo del mismo mes del año anterior,  
para medir si la estructura de estos modelos reduce el error de pronóstico.  
Seleccionamos las configuraciones con 2024 y evaluamos dos semestres de 2025;  
enero–mayo de 2026 sirve como contraste posterior de cinco meses.  
Con ello buscamos una base cuantitativa para planificar servicios y recursos.  
¿Qué precisión alcanzan los modelos ETS y SARIMA, frente a una referencia  
estacional anual, al pronosticar a seis meses los nacidos vivos registrados  
por departamento de domicilio materno del Perú durante 2025, tras seleccionar  
sus configuraciones con el historial del CNV de enero de 2015 a diciembre de 2024?

## 2.1. Objetivo general

Desarrollar y evaluar pronósticos mensuales a seis meses de nacidos vivos registrados por departamento de domicilio materno del Perú, mediante ETS, SARIMA y una referencia anual, como apoyo a la planificación de servicios y recursos materno-neonatales.

### 2.2. Objetivos específicos

| Objetivo | Producto verificable |
| --- | --- |
| Comprender la fuente y preparar series mensuales coherentes. | Diccionario de 22 variables, diagnóstico de calidad, reglas de limpieza, panel de seis campos y conciliación de los 137 meses. |
| Comparar técnicas y medir su aporte frente a la referencia anual. | Selección con 2024; evaluación de 2025 con MAE y WAPE; análisis de intervalos y contraste parcial de 2026. |
| Presentar resultados comprensibles y reproducibles por territorio. | Modelos guardados, tablas de análisis, tablero, ejemplo de interpretación y manual de consulta y actualización. |

El criterio principal de precisión compara el WAPE de los 25 ámbitos territoriales durante 2025 con el de REF_12. La serie nacional se evalúa por separado. Los criterios de preparación, incertidumbre y entrega completan la revisión del proyecto.

## 3. Metodología y técnicas de modelado

Organizamos el trabajo con CRISP-DM porque permite conectar el problema de planificación con los datos, su preparación, la construcción de modelos y la evaluación de los resultados. Cada fase aporta una decisión o un producto que se utiliza en la siguiente. Cuando encontramos una dificultad, revisamos la fase correspondiente. ETS y SARIMA son las técnicas estadísticas que comparamos dentro de este proceso. [2, 3]

### 3.1. Justificación y funcionamiento de ETS

ETS representa una serie mediante nivel, tendencia, estacionalidad y error. Actualiza sus estados con suavizamiento exponencial, dando mayor peso a la información reciente. Lo elegimos porque ofrece una descripción interpretable de la evolución mensual y permite obtener pronósticos e intervalos. Comparamos seis configuraciones con período anual de doce meses; las formas multiplicativas requieren valores positivos. La validación temporal determina cuál resulta apropiada para cada serie. [4]

### 3.2. Justificación y funcionamiento de SARIMA

SARIMA relaciona el conteo con sus valores y errores anteriores, e incorpora diferencias ordinarias o estacionales. En la notación (p,d,q)(P,D,Q)12, los órdenes describen esas relaciones y el período anual. Lo utilizamos para contrastar una explicación basada en dependencias temporales con los componentes de ETS. Revisamos la autocorrelación y comparamos ocho configuraciones definidas en el protocolo de modelado, utilizando la historia disponible en cada origen. [5]

### 3.3. Referencia y regla de comparación

La referencia anual repite el conteo del mismo mes del año anterior. Comparamos todos los candidatos en las mismas dos ventanas de 2024 y elegimos una configuración por serie solo cuando reduce el WAPE de la referencia. El orden de desempate utiliza MAE, complejidad y código del candidato. Cuando no hay mejora válida o falla el reajuste, aplicamos REF_12. La selección queda fijada antes de evaluar 2025.

## 4. Plan de aplicación del modelo CRISP-DM

El plan organiza las seis fases de CRISP-DM alrededor de una misma pregunta: con qué precisión podemos anticipar el volumen mensual registrado y cómo presentar ese resultado para apoyar la planificación materno-neonatal.

La tabla resume el trabajo y los productos de cada fase. Conservamos las fechas previstas del cronograma original.

| Fase y período previsto de 2026 | Trabajo del proyecto | Responsables | Producto |
| --- | --- | --- | --- |
| 4.1. Comprensión del negocio<br>04–06/11 | Delimitar el problema, los objetivos, la unidad departamento-mes y el horizonte. Establecer criterios de éxito vinculados con PM02 y PE01. | Gersael coordina; Mayerling delimita el análisis. Ambos revisamos. | Problema y objetivos delimitados, criterios de éxito y plan de trabajo. |
| 4.2. Comprensión de los datos<br>09–11/11 | Revisar la fuente y el diccionario; describir las variables y el volumen; explorar la evolución temporal y territorial y diagnosticar la calidad. | Mayerling analiza; Gersael comprueba la lectura y el volumen. | Diccionario, descripción, exploración gráfica y reporte de calidad. |
| 4.3. Preparación de los datos<br>12–18/11 | Seleccionar los campos, aplicar las reglas de limpieza, construir los conteos, integrar catálogo y calendario y separar las ventanas temporales. | Gersael programa; Mayerling revisa las reglas y la conciliación. | Panel mensual, reporte de limpieza y particiones temporales. |
| 4.4. Modelado<br>19–25/11 | Comparar REF_12, ETS y SARIMA en 2024, revisar el ajuste y fijar una configuración por serie para la evaluación posterior. | Gersael programa; Mayerling compara. Ambos seleccionamos. | Modelos ajustados, parámetros y selección justificada. |
| 4.5. Evaluación<br>26–30/11 | Evaluar los dos semestres de 2025 y el contraste parcial de 2026; revisar errores, incertidumbre y criterios de éxito. | Mayerling interpreta; Gersael verifica la ejecución. Ambos concluimos. | Resultados de prueba, análisis de incertidumbre y límites de uso. |
| 4.6. Despliegue<br>01–04/12 | Actualizar los parámetros hasta mayo de 2026 y entregar la consulta, el ejemplo territorial, el manual y la sustentación. | Gersael implementa; Mayerling interpreta y prepara el manual. Ambos entregamos. | Tablero de consulta, manual, informe final y sustentación. |

El diseño temporal utiliza 2015–2023 como historia inicial, 2024 para seleccionar y 2025 para evaluar. Enero–mayo de 2026 aporta un contraste parcial. En la entrega final reajustamos los parámetros hasta mayo de 2026 y presentamos junio–noviembre con el mismo horizonte de seis meses.

## 4.7. Organización y roles

Gersael se encarga de la gestión y la programación; Mayerling, del análisis de datos. Ambos participan en la interpretación de resultados y en la preparación de las conclusiones y la entrega final.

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

El plan contempla tareas en paralelo. Gersael distribuye su dedicación entre los ajustes ETS y SARIMA; Mayerling, entre el análisis de intervalos y el contraste parcial. Los hitos reúnen los productos de cada fase antes de continuar.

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

Definimos una pregunta de pronóstico, objetivos verificables y un plan que conecta la preparación de los datos con la evaluación y la consulta de resultados. Los roles y criterios se mantienen durante las seis fases.

La comprensión de los datos desarrolla este planteamiento mediante el diccionario, la descripción de la fuente, la exploración gráfica y el diagnóstico de calidad.

## Referencias

[1] Ministerio de Salud. Mapa de Procesos Institucional, documento proporcionado al proyecto. Inventario y descripción de PE01 y PM02: páginas 11, 12 y 15. Copia de consulta: Datos/Documentacion/Mapa_Procesos_MINSA.pdf.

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
