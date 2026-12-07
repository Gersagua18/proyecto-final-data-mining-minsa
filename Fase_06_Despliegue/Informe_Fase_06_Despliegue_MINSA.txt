# Fase 6. Despliegue

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Revisión integral: 07/12/2026.

## 1. Propósito del despliegue

Reunimos los pronósticos en una consulta local para facilitar su lectura por territorio. El tablero combina la historia, los valores esperados, sus intervalos y los resultados de evaluación. Lo acompañamos con un ejemplo de Moquegua y un manual para consultar y actualizar la información.

Aplicamos las cuatro tareas de despliegue de CRISP-DM: planificar la entrega, definir seguimiento y mantenimiento, presentar el informe final y revisar la experiencia del proyecto. Elegimos una aplicación local para facilitar la consulta de los pronósticos, la comparación con los datos históricos y el análisis territorial para la planificación.

| Tarea de CRISP-DM | Aplicación en el proyecto |
| --- | --- |
| Planificar el despliegue | Consulta local del histórico y seis meses de pronóstico, con exportación CSV. |
| Seguimiento y mantenimiento | Revisión mensual propuesta de calidad, error, intervalos y estabilidad. |
| Informe final | Síntesis de las seis fases y resultados favorables y desfavorables. |
| Revisión del proyecto | Lecciones, responsables y siguientes iteraciones. |

Conservamos el cronograma del 4 de noviembre al 4 de diciembre de 2026. Sus fechas organizan las actividades y entregables previstos del proyecto. La comprobación técnica de esta entrega corresponde al 30 de noviembre de 2026.

## 2. Datos disponibles y contrato de demostración

La fuente contiene 5 065 065 registros y 22 variables, de enero de 2015 a mayo de 2026. La preparación conserva todos los registros y trata por separado 9 181 domicilios desconocidos. El panel conocido comprende 3 425 filas territoriales; las 137 filas nacionales incluyen también los desconocidos.

La unidad es el departamento-mes según domicilio materno: 24 departamentos y Callao. El modelo nacional se estima por separado e incluye los domicilios desconocidos. Los pronósticos permiten analizar necesidades territoriales y orientar la planificación de servicios, capacidad, personal y presupuesto. No se impone que los pronósticos territoriales sumen el nacional.

El origen es mayo de 2026. Entrenamos con 137 meses y emitimos seis pasos: junio–noviembre de 2026. Aunque esos meses ya transcurrieron al elaborar la entrega, no existen observaciones suyas en el corte. Presentamos una demostración histórica, sin calcular precisión para esos seis meses.

| Elemento fijado | Contenido |
| --- | --- |
| Entrada | Ventana DEMO2026 de fase 3: historia y entradas, sin objetivos. |
| Selección | Configuraciones congeladas de fase 4; no se vuelven a elegir con 2025. |
| Actualización | Reestimación de parámetros hasta mayo de 2026. |
| Trazabilidad | Ocho insumos y SHA-256 del código, selección y modelos. |
| Salida | 26 modelos, 156 pronósticos e intervalos y 3 562 filas históricas. |

La lectura del reajuste se limita a los insumos de demostración. El tablero incorpora después las métricas de fase 5 para explicar el comportamiento histórico, sin usarlas para cambiar configuraciones.

## 3. Modelo disponible para consulta

La estrategia mantiene ETS, SARIMA y REF_12. ETS actualiza nivel, tendencia y estacionalidad mediante suavizamiento exponencial. SARIMA relaciona valores y errores pasados e incorpora diferencias y estructura anual. REF_12 utiliza el mismo mes del año anterior y permite comprobar si la complejidad aporta una mejora.

| Resultado del reajuste | Cantidad | Interpretación |
| --- | --- | --- |
| ETS | 13 | Doce territorios y el modelo nacional. |
| SARIMA | 11 | Configuraciones elegidas con validación temporal. |
| REF_12 | 2 | Cajamarca y Cusco conservan la referencia de fase 4. |
| Respaldos nuevos por fallo | 0 | Los 26 ajustes de esta demostración terminaron correctamente. |

Si falla el ajuste o el cálculo de intervalos, la regla prevista aplica REF_12 y registra la causa. No ejecutamos una nueva búsqueda para ocultar un fallo. El respaldo de Ucayali en el contraste de 2026 no cambia su configuración fija: el reajuste de demostración pudo utilizar SARIMA_03.

Conservamos los métodos de incertidumbre de fase 4: simulación condicional para ETS, distribución predictiva condicional para SARIMA y aproximación normal a partir de diferencias estacionales para la referencia. ETS usa 2 000 trayectorias y semilla registrada. Los límites se restringen a conteos no negativos y contienen al punto. El nivel nominal de 95 % no garantiza cobertura futura ni incorpora todos los cambios de registro o contexto.

## 4. Aplicación de consulta

![Figura 1. Consulta local de Moquegua. El histórico termina en mayo de 2026; el horizonte posterior carece de observaciones en este corte.](graficos/tablero_escritorio.png)

Elegimos uno de los 26 ámbitos, revisamos demostración, prueba 2025 o contraste parcial 2026, ampliamos el contexto histórico y mostramos u ocultamos la referencia. El gráfico distingue observado, pronóstico e intervalo; la tabla conserva el detalle mensual. El CSV mantiene los decimales y deja vacío el observado que no existe.

La evaluación compara WAPE, MAE, cobertura y amplitud frente a la referencia. Las advertencias señalan los territorios con mayor error en 2025 y el contraste nacional desfavorable de 2026. La vista de alcance explica domicilio, desconocidos y corte único. El tablero se abre sin servidor y utiliza información agregada.

## 5. Ejemplo territorial: Moquegua

Seleccionamos Moquegua, código 18, y la demostración de 2026. Aplicamos SARIMA_02 reajustado con enero de 2015–mayo de 2026. La tabla presenta cantidades esperadas e incertidumbre mensual; no una asignación de capacidad sanitaria.

| Mes de 2026 | Pronóstico | Inferior 95 % | Superior 95 % | Referencia |
| --- | --- | --- | --- | --- |
| Junio | 134,4 | 96,7 | 172,1 | 141,0 |
| Julio | 136,1 | 92,1 | 180,1 | 151,0 |
| Agosto | 139,7 | 87,1 | 192,2 | 152,0 |
| Septiembre | 145,8 | 87,1 | 204,5 | 149,0 |
| Octubre | 142,9 | 78,2 | 207,6 | 135,0 |
| Noviembre | 124,5 | 54,4 | 194,5 | 126,0 |

La suma de puntos es 823,3 nacimientos esperados, con promedio mensual de 137,2. La referencia anual suma 854,0. Redondeamos para comunicar; el CSV conserva los decimales del cálculo.

No sumamos límites inferiores y superiores como si produjeran un intervalo conjunto, porque ese cálculo requiere considerar la dependencia entre errores. Tampoco calculamos WAPE ni cobertura de junio–noviembre: faltan las observaciones.

El ejercicio permite identificar diferencias mensuales de volumen esperado para discutirlas junto con información local. Una decisión real necesitaría datos de cobertura, capacidad, establecimiento de atención y demanda, además de revisión con responsables del servicio.

## 6. Evidencia que respalda la entrega

| Evaluación | Estrategia | Referencia | Lectura |
| --- | --- | --- | --- |
| Territorial 2025 · WAPE | 4,22 % | 6,07 % | Mejora del conjunto. |
| Territorial 2025 · MAE | 52,87 | 76,10 | Nacimientos por territorio-mes. |
| Nacional 2025 · WAPE | 1,26 % | 3,59 % | Serie independiente. |
| Territorial ene–may 2026 · WAPE | 3,48 % | 4,38 % | Contraste parcial favorable. |
| Nacional ene–may 2026 · WAPE | 1,77 % | 1,01 % | Contraste desfavorable. |

En 2025 mejoraron 17 ámbitos, seis empeoraron y dos igualaron. Los desfavorables fueron Arequipa, Ica, Loreto, San Martín, Tumbes y Ucayali. La mejora conjunta no implica superioridad en todos los territorios ni significación estadística demostrada.

La cobertura territorial fue 296/300, equivalente a 98,67 %, con amplitud media de 423,80 nacimientos. Quedaron sobre el límite superior Áncash enero, Ica enero y marzo y Tacna enero de 2025. La cobertura alta junto con bandas amplias requiere estudiar calibración y utilidad.

La selección utilizó 2024. La prueba 2025 y el contraste 2026 conservan sus orígenes. El corte único carece de fechas de inscripción y versiones históricas: la evaluación es retrospectiva y no demuestra disponibilidad real de cada certificado en esos orígenes. Los objetivos ya preparados y revisados impiden afirmar una prueba ciega o preregistrada.

Usamos WAPE = 100 × suma de errores absolutos / suma de observados, para comparar error relativo al volumen; MAE = suma de errores absolutos / n, para expresarlo en nacimientos. La cobertura mide el porcentaje de observados dentro del intervalo y la amplitud media su anchura. Estas métricas se aplican a períodos con observados; no a la demostración.

## 7. Plan de seguimiento y mantenimiento

Proponemos revisar la aplicación mensualmente cuando exista un corte utilizable. Primero comprobamos la fuente; después preparamos el panel, reestimamos las configuraciones y revisamos la salida. Este plan organiza el seguimiento por cortes y versiones de datos.

| Control | Método y motivo | Respuesta |
| --- | --- | --- |
| Fuente | SHA-256, conteo y esquema para detectar cambios. | Conservar fuente nueva y diferencias de versión. |
| Calidad | Completitud, dominio, coherencia y unicidad del agregado. | Revisar incidencias y meses incompletos; no inventar ceros. |
| Estabilidad | Convergencia, parámetros y motivo de respaldo. | Aplicar REF_12 si corresponde y explicar la causa. |
| Precisión al llegar observados | MAE, WAPE y sesgo por origen, territorio y horizonte. | Revisar deterioro y madurez del registro. |
| Incertidumbre | Cobertura y amplitud por mes y ámbito. | Estudiar recalibración con validación separada. |
| Utilidad | Ejercicios de consulta y revisión con futuros usuarios. | Registrar hallazgos; no presumir aceptación. |

No fijamos retrospectivamente un umbral de error o amplitud útil que no se acordó al inicio. Una regla operativa de aceptación tendrá que definirse con responsables y datos adecuados. Son señales de revisión el deterioro frente a referencia, los datos mensuales ausentes, los fallos de ajuste y los cambios de clasificación.

## 8. Actualización y recuperación

Una actualización requiere una fuente nueva y una versión separada del panel; no consiste en cambiar la fecha del tablero. La ventana nueva debe terminar en el corte disponible, contener seis pasos futuros y no aportar objetivos del horizonte.

Conservamos fuente y huella, repetimos comprensión y preparación, registramos la ventana en el protocolo temporal, ejecutamos el reajuste en una carpeta nueva, construimos el tablero y comprobamos modelos, CSV y enlaces. El manual incluye comandos para repetir esta entrega y argumentos para otra ventana.

Actualizar parámetros mantiene las configuraciones de fase 4. Cambiar la selección por los hallazgos de 2025 exige volver a modelado y evaluación con una prueba posterior; 2025 deja de ser una prueba nueva para esa decisión.

| Situación | Recuperación prevista |
| --- | --- |
| Fallo de ajuste o intervalo | REF_12 con motivo; revisar antes de sustituir una versión aceptada. |
| Salida incompleta | Conservar versión anterior y registro del fallo; corregir la causa. |
| Modelo alterado | Comparar huella con manifiesto y recuperar copia íntegra. |
| Sin corte nuevo | Mantener la demostración histórica; no presentarla como pronóstico actual. |

## 9. Comprobación y cumplimiento de criterios

Pasaron 90 controles de datos y modelos: entradas cerradas, integridad, ausencia de objetivos futuros, concordancia del tablero con los CSV y reproducción de 156 puntos e intervalos desde los modelos guardados. Los manifiestos de modelado y evaluación permanecen íntegros.

Recorrimos las 78 combinaciones de territorio y período del tablero y comprobamos su consulta, exportación CSV, impresión, navegación por teclado y vista móvil. La revisión documental contrasta las nueve versiones PDF y Word con sus tablas y textos en Markdown y TXT.

| Criterio | Estado de la entrega |
| --- | --- |
| C1 · Comprensión y preparación | Cumplido en el alcance: calidad, panel y trazabilidad documentados. |
| C2 · Precisión | Cumplido en WAPE conjunto 2025: 4,22 % frente a 6,07 %. |
| C3 · Incertidumbre | Documentada y medida; no acredita calibración futura. |
| C4 · Entrega | Cumplido conforme al plan del proyecto: consulta, ejemplo, manual, informe y sustentación. |
| Objetivo amplio de negocio | Referencia predictiva disponible; revisión de aplicación con usuarios prevista. |

La revisión integral del 7 de diciembre vuelve a comprobar datos, modelos y documentos, actualiza el estado de entrega de la fase 5 y protege las carpetas al repetir los procesos. Los resultados del experimento mantienen sus valores y sus orígenes.

## 10. Revisión del proyecto y conclusiones

| Responsable | Función | Seguimiento previsto |
| --- | --- | --- |
| Gersael Rojas Quijano | Gestor y programador | Versiones, reajuste, tablero y comprobaciones técnicas. |
| Mayerling Dayana Pancca Ccalla | Analista | Calidad, interpretación territorial y contraste con referencia. |
| Ambos integrantes | Conclusiones y sustentación | Revisión del informe y propuesta de próximas iteraciones. |

La primera lección es que una mejora agregada puede coexistir con deterioro local; por eso conservamos la referencia y ambas lecturas. La segunda es analizar conjuntamente la cobertura y la amplitud de los intervalos. La tercera es relacionar la evolución territorial de los nacimientos con el análisis de necesidades y la planificación de servicios.

Completamos las seis fases con modelos consultables y una evaluación reproducible. El seguimiento propone revisar los territorios con mayor error, incorporar nuevos cortes y estudiar incertidumbre, estabilidad y coherencia entre niveles antes de una nueva selección.

Referencias metodológicas: IBM, CRISP-DM, despliegue: https://www.ibm.com/docs/en/spss-modeler/18.6.0?topic=deployment-overview ; guía en español: https://public.dhe.ibm.com/software/analytics/spss/documentation/modeler/14.2/es/CRISP-DM.pdf . Fuente empírica: CNV, DATOS_ABIERTOS_CNV_31052026.CSV, conservada en Datos/Originales. Evidencias propias: informes, contratos y tablas de las fases 2–6.
