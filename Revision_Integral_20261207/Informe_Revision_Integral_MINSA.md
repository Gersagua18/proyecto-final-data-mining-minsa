# Revisión integral del proyecto

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Revisión integral: 07/12/2026.

## 1. Resultado de la revisión

Revisamos la coherencia entre el problema, las seis fases de CRISP-DM, los datos, los programas, los modelos y los documentos. Contrastamos la fuente completa, repetimos la preparación y verificamos los pronósticos y sus métricas. Los hallazgos corregidos se concentran en el estado de entrega, la protección de las salidas, las instrucciones, la trazabilidad y la presentación de los informes.

Las cifras revisadas coinciden con la evidencia del experimento. Los 52 archivos de modelos conservan sus bytes: 26 corresponden a la prueba de fase 4 y 26 a la consulta de fase 6. El reajuste en una carpeta nueva reproduce los mismos 156 puntos e intervalos.

| Elemento | Resultado comprobado |
| --- | --- |
| Fuente CNV | 5 065 065 registros, 22 campos y 137 meses; mismo SHA-256 del corte de mayo de 2026. |
| Preparación | 3 425 filas territoriales; 137 nacionales y 137 de domicilio desconocido; conciliación mensual con diferencia cero. |
| Limpieza | 402 incidencias estructurales interpretadas; 9 181 domicilios desconocidos conservados; cero exclusiones e imputaciones. |
| Modelos | 26 configuraciones fijadas; 52 artefactos preservados entre las dos fases. |
| Entrega | Tablero, 156 pronósticos, ejemplo de Moquegua, manual, informe final y sustentación. |
| Cronograma | 43 tareas; 40 asignaciones efectivas y 46 dependencias; fechas y duraciones coherentes entre MPP y XML. |

La revisión mantiene el propósito del proyecto: aportar una base cuantitativa para analizar necesidades materno-neonatales y orientar la planificación de servicios, capacidad, personal y presupuesto.

## 2. Correcciones de funcionamiento y coherencia

| Código / prioridad | Hallazgo | Corrección aplicada |
| --- | --- | --- |
| R01 / Alta | La fase 5 y la guía mantenían la fase 6 como pendiente. | Actualizamos informes, criterios, objetivos, iteraciones y recorrido; C4 figura cumplido con la entrega comprobada. |
| R02 / Alta | El perfilado y la preparación aceptaban destinos existentes; la evaluación escribía el protocolo antes de comprobar su contrato. | Los programas se detienen antes de escribir; el reajuste exige una carpeta nueva y protege las otras fases. |
| R03 / Media | Una corrección del ejecutor podía confundirse con el código que produjo los artefactos originales. | Conservamos el texto exacto de los ejecutores originales y sus huellas; registramos por separado el código revisado. |
| R04 / Media | El manual citaba requirements_modelado.txt, que no existe. | La instalación utiliza requirements.txt en la raíz y el entorno Python de la versión entregada. |
| R05 / Media | Algunos textos dejaban ambiguo qué modelo corresponde a la prueba y cuál a la consulta final. | Distinguimos los 26 artefactos con origen diciembre de 2024 de los 26 actualizados hasta mayo de 2026. |
| R06 / Media | Las celdas con saltos de línea o barras de fórmulas rompían algunas tablas. | Corregimos su representación y comprobamos las tablas de los nueve documentos. |

Los contratos de fases 5 y 6 conservan el código exacto de las ejecuciones originales en configuracion/codigo_ejecucion_20261130.txt. La revisión vigente tiene una huella propia. Así distinguimos el experimento que generó los resultados de las mejoras posteriores para repetirlo con seguridad.

Las repeticiones del perfilado, la preparación y el reajuste utilizan carpetas nuevas. En la evaluación, la comprobación del contrato ocurre antes de cualquier escritura. Las instrucciones de las fases 2 y 3 dirigen también los gráficos a la misma carpeta de repetición.

## 3. Actualización de informes y materiales

| Código / prioridad | Hallazgo | Corrección aplicada |
| --- | --- | --- |
| R07 / Media | Los objetivos estaban repartidos entre el problema y los criterios, sin una formulación explícita. | Añadimos objetivo general y tres objetivos específicos; el problema conserva veinte líneas. |
| R08 / Media | El informe describía el panel de seis campos, pero faltaba el diccionario completo de las ocho entradas. | Incorporamos definición, tipo y uso de cada campo en el informe, la tabla CSV y la preparación. |
| R09 / Media | El mapa de procesos citado estaba solo en los antecedentes del proyecto anterior. | Añadimos la copia proporcionada del mapa del MINSA y comprobamos PE01 y PM02 en sus páginas 11, 12 y 15. |
| R10 / Media | Varias instrucciones y metadatos conservaban fechas fijas sin distinguir ejecución original y revisión. | Los documentos identifican la revisión del 07/12/2026; las repeticiones registran su fecha efectiva y conservan la versión del estudio. |
| R11 / Baja | Había referencias a tareas futuras ya realizadas y párrafos repetitivos sobre archivos o alcance. | Reescribimos introducciones y conclusiones con una voz directa; mantuvimos las fórmulas, métodos y resultados. |
| R12 / Baja | Una nota del cronograma nativo mantenía una frase antigua sobre el uso del proyecto. | La nota se actualizó; el MPP sigue siendo legible y conserva tareas, fechas, duraciones, dependencias y asignaciones. |
| R13 / Media | El recorrido ya calculaba RMSE, pero faltaba explicarlo en el informe de evaluación. | Añadimos fórmula, justificación y valores recalculados sobre las mismas predicciones; WAPE sigue siendo el criterio de selección. |

Los nueve documentos principales están actualizados en PDF, Word, Markdown y TXT, con los roles y las fechas previstas del proyecto. La sustentación mantiene diez diapositivas en PDF y PowerPoint. Revisamos las tablas, las fórmulas, las referencias locales y la correspondencia del contenido entre formatos.

## 4. Comprobaciones y conclusiones

| Grupo de comprobaciones | Controles correctos |
| --- | --- |
| Modelado de fase 4 | 29 |
| Evaluación de fase 5 | 27 |
| Despliegue de fase 6 | 90 |
| Documentos, datos y coherencia de artefactos | 97 |
| Protecciones y reajuste completo | 15 |
| Interfaz: escritorio, móvil y 78 combinaciones | 12 |
| Total | 270 |

El recálculo recorrió las 5 065 065 filas de la fuente y reprodujo las tablas originales. La preparación revisada mantuvo los conteos e incorporó el diccionario de entradas. Las verificaciones reconstruyen la selección, contrastan las métricas y reproducen los modelos guardados. El recorrido de las seis fases funciona con el estado de entrega actualizado.

El cronograma nativo fue leído con MPXJ 16.11.0 y contrastado con el XML. Coinciden las tareas, fechas, duraciones y dependencias; las asignaciones efectivas también coinciden. La carga máxima revisada es 100 % para cada integrante y se cumplen las 46 relaciones de precedencia.

### Líneas de seguimiento del modelo

La evaluación mantiene sus resultados: WAPE territorial 2025 de 4,22 % frente a 6,07 % de REF_12; 17 ámbitos mejoran, seis presentan mayor error y dos conservan la referencia. El seguimiento estudia esos ámbitos, el contraste nacional de 2026 y la incertidumbre en una nueva iteración con otros períodos de evaluación.

La siguiente actualización incorpora una fuente nueva y revisa los rangos de fechas, las ventanas y los controles antes de reajustar. Los resultados actuales mantienen el corte de mayo de 2026 y su diseño temporal.

Evidencia: Hallazgos_y_Correcciones.csv y resultados/resumen_verificaciones.json. Los resultados detallados incluyen modelos_preservados.csv, documentos_y_datos.json, guardas_y_reajuste.json, navegador.json, cronograma.json y rmse_recalculado.csv.

[Resumen de verificaciones](resultados/resumen_verificaciones.json) · [Hallazgos y correcciones](Hallazgos_y_Correcciones.csv) · [Modelos preservados](resultados/modelos_preservados.csv)
