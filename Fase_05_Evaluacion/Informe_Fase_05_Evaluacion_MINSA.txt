# Fase 5. Evaluación

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Análisis: 30/11/2026.

## 1. Evaluación de los resultados

### 1.1. Propósito y relación con el problema

En esta fase evaluamos si los pronósticos construidos aportan una mejora útil para el problema definido al inicio del proyecto. Nuestro propósito es anticipar el volumen mensual de nacidos vivos registrados por departamento de domicilio materno del Perú, a seis meses, como referencia para la planificación de servicios materno-neonatales vinculada con PE01 y PM02 del MINSA.

La fase 4 permitió comparar configuraciones durante 2024. Ahora evaluamos las configuraciones fijadas sobre los dos semestres de 2025 y contrastamos enero–mayo de 2026. Además del error técnico, revisamos los criterios de éxito originales, los límites del uso previsto y las tareas que deben continuar. Este vínculo entre resultados y objetivos corresponde a la evaluación de CRISP-DM. [1]

### 1.2. Pregunta que respondemos

¿Qué precisión alcanzan los modelos ETS y SARIMA, frente a una referencia estacional anual, al pronosticar a seis meses los nacidos vivos registrados por departamento de domicilio materno del Perú durante 2025, tras seleccionar sus configuraciones con el historial del CNV de enero de 2015 a diciembre de 2024?

### 1.3. Base de la evaluación

Partimos de los datos conciliados en fase 3 y de la selección de fase 4: doce ETS, once SARIMA y dos referencias entre los 25 ámbitos territoriales; nacional se modela de forma independiente con ETS_M_A_M. Conservamos la referencia de Cajamarca y el respaldo ya fijado para Cusco. No buscamos nuevos órdenes, familias o parámetros de selección utilizando los errores de prueba.

El corte CNV de mayo de 2026 conserva 5 065 065 registros. Los 9 181 domicilios desconocidos siguen contabilizados aparte y dentro del total nacional, sin distribuirlos artificialmente entre departamentos. Domicilio materno no equivale al establecimiento de atención; los resultados expresan conteos registrados, no tasas, capacidad hospitalaria ni presupuesto.

La conclusión de esta fase se limita al alcance académico y retrospectivo del proyecto. Obtener menor error es una evidencia favorable, pero no demuestra por sí mismo una mejora de las decisiones institucionales.

## 1.4. Procedimiento aplicado

Aplicamos evaluación temporal fuera de la selección: conservamos las configuraciones elegidas con 2024 y contrastamos sus pronósticos con observaciones de períodos posteriores. La separación entre valores usados para ajustar y valores usados para evaluar permite medir error de pronóstico, en lugar de confundirlo con residuo del entrenamiento. [2]

| Ventana | Historia y origen | Horizonte evaluado | Aplicación |
| --- | --- | --- | --- |
| Prueba 1 | Enero 2015–diciembre 2024; 120 meses. | Enero–junio 2025; seis meses. | Reutilizamos los 156 pronósticos emitidos en fase 4. |
| Prueba 2 | Enero 2015–junio 2025; 126 meses. | Julio–diciembre 2025; seis meses. | Reajustamos parámetros de la misma configuración. |
| Contraste parcial | Enero 2015–diciembre 2025; 132 meses. | Enero–mayo 2026; cinco meses. | Comprobamos comportamiento posterior; no sustituye la prueba de 2025. |

Cada origen produce todo su horizonte sin incorporar sus valores futuros. En julio de 2025 sí podemos utilizar enero–junio de ese año porque ya transcurrieron; esa actualización de parámetros estaba prevista. Si falla un ajuste o sus intervalos, aplicamos REF_12 y registramos la causa. Consultamos los objetivos después de producir los pronósticos del nivel y ventana.

### 1.5. Medidas de evaluación

| Medida | Fórmula y propósito |
| --- | --- |
| MAE | Σ|ŷ−y| / n. Error medio expresado en nacimientos. |
| WAPE (%) | 100 × Σ|ŷ−y| / Σy. Compara error absoluto con volumen observado. |
| Cobertura 95 (%) | 100 × Σ1[L ≤ y ≤ U] / n. Proporción de observaciones dentro de la banda nominal. |
| Amplitud media | Σ(U−L) / n. Anchura del intervalo en nacimientos. |
| Sesgo relativo (%) | 100 × Σ(ŷ−y) / Σy. Positivo: sobreestimación; negativo: subestimación. |

Sumamos errores absolutos y conteos para el WAPE conjunto territorial; no promediamos porcentajes departamentales ni añadimos el total nacional. El sesgo es un diagnóstico descriptivo adicional: sus signos pueden compensarse entre territorios y no sustituyen al WAPE. Conservamos los pronósticos decimales para medir el error.

## 1.6. Resultado principal de la prueba 2025

Evaluamos 300 observaciones territoriales: 25 ámbitos por doce meses, obtenidos mediante dos pronósticos semestrales. Representan 375 921 nacidos vivos registrados con domicilio identificado. Nacional comprende 376 837 registros y doce observaciones, incluidos 916 domicilios desconocidos en ese año.

| Nivel / período | WAPE sel. (%) | WAPE ref. (%) | MAE sel. | MAE ref. |
| --- | --- | --- | --- | --- |
| Territorial / 2025 | 4,22 | 6,07 | 52,87 | 76,10 |
| Territorial / sem. 1 | 4,64 | 6,64 | 59,26 | 84,92 |
| Territorial / sem. 2 | 3,79 | 5,48 | 46,49 | 67,29 |
| Nacional / 2025 | 1,26 | 3,59 | 396,12 | 1 127,25 |
| Nacional / sem. 1 | 1,34 | 4,64 | 429,66 | 1 486,33 |
| Nacional / sem. 2 | 1,18 | 2,50 | 362,59 | 768,17 |

El WAPE conjunto territorial baja de 6,07 % a 4,22 %, una mejora de 1,85 puntos porcentuales y una reducción relativa de 30,53 %. El MAE disminuye de 76,10 a 52,87 nacimientos por territorio-mes. Por tanto, se cumple el criterio de precisión acordado en fase 1.

### 1.7. Lectura por familia seleccionada

| Familia fijada | Ámbitos | WAPE selección (%) | WAPE ref. en los mismos ámbitos (%) |
| --- | --- | --- | --- |
| ETS | 12 | 3,12 | 5,58 |
| SARIMA | 11 | 6,13 | 7,08 |
| REFERENCIA | 2 | 6,76 | 6,76 |

La tabla por familia agrupa únicamente los territorios asignados a ella antes de la prueba. Comparamos cada grupo con la referencia de esos mismos territorios. No es una comparación de ETS y SARIMA sobre idénticas series ni permite concluir que una familia sea universalmente superior.

La selección territorial combina las familias y conserva las referencias cuando corresponde. Nacional alcanza un WAPE de 1,26 %, frente a 3,59 % de su referencia. Este resultado independiente no se mezcla con la medida territorial.

## 1.8. Resultados por departamento y Callao

La mejora del conjunto no se distribuye de manera uniforme: 17 ámbitos mejoran, seis empeoran y dos igualan la referencia. Presentamos todos los resultados, manteniendo la selección anterior a la prueba.

| Territorio | Configuración fija | WAPE sel. (%) | WAPE ref. (%) | MAE sel. | Resultado |
| --- | --- | --- | --- | --- | --- |
| Amazonas | ETS_A_Ad_A | 2,96 | 6,16 | 12,69 | Mejora |
| Áncash | ETS_M_A_M | 4,19 | 6,20 | 48,62 | Mejora |
| Apurímac | ETS_A_Ad_A | 3,37 | 6,89 | 16,46 | Mejora |
| Arequipa | ETS_A_N_A | 4,31 | 3,76 | 55,25 | Empeora |
| Ayacucho | ETS_A_Ad_A | 2,43 | 7,71 | 16,12 | Mejora |
| Cajamarca | REF_12 | 7,16 | 7,16 | 111,92 | Iguala |
| Callao | ETS_A_A_A | 3,59 | 5,42 | 33,00 | Mejora |
| Cusco | REF_12 | 6,30 | 6,30 | 84,92 | Iguala |
| Huancavelica | SARIMA_06 | 3,81 | 8,57 | 15,29 | Mejora |
| Huánuco | SARIMA_06 | 4,42 | 7,72 | 44,09 | Mejora |
| Ica | ETS_M_N_M | 5,63 | 4,84 | 58,35 | Empeora |
| Junín | SARIMA_02 | 3,32 | 4,49 | 49,68 | Mejora |
| La Libertad | ETS_A_Ad_A | 2,50 | 3,58 | 47,89 | Mejora |
| Lambayeque | ETS_A_N_A | 5,55 | 5,89 | 66,91 | Mejora |
| Lima | ETS_M_A_M | 2,18 | 5,98 | 181,79 | Mejora |
| Loreto | SARIMA_03 | 7,51 | 7,29 | 119,01 | Empeora |
| Madre de Dios | SARIMA_02 | 9,40 | 12,29 | 30,77 | Mejora |
| Moquegua | SARIMA_02 | 5,26 | 11,56 | 8,08 | Mejora |
| Pasco | SARIMA_06 | 8,38 | 11,49 | 25,22 | Mejora |
| Piura | ETS_A_N_A | 3,55 | 5,53 | 74,00 | Mejora |
| Puno | ETS_M_A_M | 2,92 | 6,15 | 28,02 | Mejora |
| San Martín | SARIMA_07 | 6,25 | 5,37 | 68,88 | Empeora |
| Tacna | SARIMA_05 | 6,83 | 6,84 | 18,30 | Mejora |
| Tumbes | SARIMA_03 | 11,04 | 8,44 | 32,38 | Empeora |
| Ucayali | SARIMA_03 | 7,46 | 7,25 | 74,13 | Empeora |

Arequipa, Ica, Loreto, San Martín, Tumbes y Ucayali presentan mayor WAPE que la referencia durante 2025. Cajamarca y Cusco la igualan porque conservan REF_12. Estos resultados no se utilizan para cambiar retroactivamente las configuraciones: orientan las próximas iteraciones.

## 1.9. Distribución territorial de la mejora

![Figura 1. WAPE de prueba durante 2025 por departamento y Callao. Cada par muestra la selección fijada y su referencia. Elaboración propia.](graficos/01_wape_prueba_por_territorio.png)

Cuando el punto de selección queda a la derecha de la referencia, el modelo empeora en ese territorio. Tumbes presenta el mayor WAPE seleccionado de prueba, 11,04 %, frente a 8,44 % de la referencia. La diferencia es relevante para orientar la revisión local aunque su volumen tenga poco peso en el indicador conjunto.

El WAPE conjunto pondera indirectamente por volumen. Por ello no lo interpretamos como garantía de precisión departamental. La próxima versión debe atender a los seis ámbitos que empeoran, junto con los errores absolutos y la incertidumbre de cada uno, sin ocultarlos detrás de la mejora agregada.

## 1.10. Lectura temporal de los pronósticos

![Figura 2. Prueba 2025: observaciones, selección fija, referencia e intervalos para Perú y Moquegua. La línea vertical separa los dos orígenes semestrales. Elaboración propia.](graficos/02_prueba_nacional_moquegua.png)

En la serie nacional, ETS_M_A_M reduce el error frente a la repetición anual y tiende a subestimar: su sesgo relativo es -1,16 %. La proximidad del pronóstico a las observaciones no implica que se haya ajustado con los meses del horizonte; los tramos se producen desde diciembre de 2024 y junio de 2025.

En Moquegua, SARIMA_02 obtiene WAPE 5,26 %, frente a 11,56 % de la referencia, y MAE 8,08 nacimientos por mes. El resultado aporta una referencia de volumen local, pero la amplitud media del intervalo es 111,73 nacimientos. La precisión puntual y la incertidumbre deben leerse juntas.

No atribuimos estos resultados a una causa clínica o demográfica concreta. Para explicar cambios de registro, movilidad o atención se necesitarían otras variables y una revisión institucional.

## 1.11. Errores por horizonte y sesgo

![Figura 3. WAPE de prueba 2025 según el mes del horizonte. Cada punto combina los dos orígenes, sin convertir la prueba en doce reajustes mensuales. Elaboración propia.](graficos/03_error_por_horizonte_2025.png)

El WAPE territorial seleccionado varía entre 3,92 % y 4,78 % según el paso del horizonte; el cuarto mes presenta el mayor error de este conjunto. El error no aumenta de manera monótona con la distancia al origen. Estos valores describen dos observaciones temporales por horizonte y territorio, por lo que no establecen un patrón universal.

| Nivel / estrategia | Sesgo relativo (%) | Lectura |
| --- | --- | --- |
| Territorial / selección | 0,09 | Ligera sobreestimación neta. |
| Territorial / referencia | 3,57 | Sobreestimación neta mayor. |
| Nacional / selección | -1,16 | Subestimación. |
| Nacional / referencia | 3,52 | Sobreestimación. |

Un sesgo territorial cercano a cero puede resultar de compensar sobreestimaciones y subestimaciones. En los territorios asignados a ETS el sesgo conjunto es 0,73 % y en los asignados a SARIMA es −3,89 %. La compensación no elimina sus errores absolutos; mantenemos WAPE y MAE como medidas principales.

No realizamos una prueba formal de superioridad estadística ni interpretamos la reducción del error como ahorro económico. Las series comparten contexto temporal y contamos con un solo año principal de prueba.

## 1.12. Evaluación de la incertidumbre

Conservamos los métodos de fase 4: aproximación normal con diferencias anuales para la referencia; 2 000 trayectorias condicionales en ETS; distribución predictiva gaussiana en SARIMA. Se mantienen las reglas de no negatividad y semillas reproducibles. No recalibramos las bandas utilizando la prueba.

| Ámbito / estrategia | Cobertura (%) | Amplitud media | Amplitud / volumen (%) |
| --- | --- | --- | --- |
| Territorial / selección | 98,67 | 423,80 | 33,82 |
| Territorial / referencia | 99,33 | 676,13 | 53,96 |
| Nacional / selección | 100,00 | 5 759,35 | 18,34 |
| Nacional / referencia | 100,00 | 12 423,01 | 39,56 |

La selección cubre 296 de las 300 observaciones territoriales, 98,67 %, con amplitud media de 423,80 nacimientos. La referencia cubre 298 de 300, 99,33 %, con amplitud mayor. Nacional cubre doce de doce en ambas estrategias. La amplitud relativa se calcula como 100 × suma de anchuras / suma de valores observados; es descriptiva y no un límite de aceptación.

| Territorio | Mes de 2025 | Real | Límite superior 95 |
| --- | --- | --- | --- |
| Áncash | 2025-01 | 1254 | 1 242,67 |
| Ica | 2025-01 | 1059 | 1 054,28 |
| Ica | 2025-03 | 1251 | 1 182,99 |
| Tacna | 2025-01 | 301 | 300,11 |

Los cuatro valores fuera de la banda seleccionada superan su límite superior. Ica contiene diez de doce valores, 83,33 %, aunque la cobertura conjunta es elevada. Este caso muestra que el indicador nacional o agregado puede ocultar problemas locales.

El nivel 95 % es nominal. No se fijó en fase 1 una tolerancia de calibración o una amplitud máxima útil para planificar, y no la inventamos después de observar la prueba. La cobertura alta, las bandas amplias y las alertas residuales previas impiden afirmar una calibración garantizada o una adecuación operativa de todos los intervalos.

La medición de cobertura y amplitud cumple el criterio documental de incertidumbre. Acordar su utilidad para una decisión concreta requiere definir tolerancias con los usuarios y comprobarlas en otra evaluación temporal.

## 1.13. Contraste parcial enero–mayo de 2026

| Nivel / estrategia | WAPE (%) | MAE | Cobertura (%) |
| --- | --- | --- | --- |
| Territorial / selección | 3,48 | 44,43 | 98,40 |
| Territorial / referencia | 4,38 | 55,93 | 98,40 |
| Nacional / selección | 1,77 | 568,05 | 100,00 |
| Nacional / referencia | 1,01 | 323,20 | 100,00 |

![Figura 4. Contraste nacional de cinco meses desde diciembre de 2025. La referencia resulta más precisa que el modelo nacional en este período. Elaboración propia.](graficos/04_contraste_nacional_2026.png)

En el conjunto territorial, la selección mantiene una mejora: WAPE 3,48 % frente a 4,38 %. Sin embargo, el resultado nacional se invierte: ETS_M_A_M obtiene 1,77 % y la referencia 1,01 %. El modelo nacional subestima los cinco meses. El resultado favorable de 2025 no se generaliza a todo período posterior.

Ucayali no converge al reajustar SARIMA_03 hasta diciembre de 2025. Aplicamos REF_12 para esos cinco pronósticos y conservamos el fallo en el registro. La selección de Ucayali sigue siendo SARIMA_03: el respaldo es una actuación prevista para ese origen, no una nueva elección con los errores de 2026.

El contraste comprende 125 observaciones territoriales y cinco nacionales. Evalúa cinco pasos, no seis; no agregamos junio ni completamos objetivos inexistentes. Sus resultados son secundarios y no se mezclan con el criterio principal de 2025. El corte de mayo no permite demostrar estabilidad para el resto de 2026.

## 2. Revisión de los criterios de éxito

Revisamos los cuatro criterios acordados en fase 1 y conservamos su significado. No incorporamos un porcentaje mínimo de mejora ni una tolerancia de intervalo después de conocer los resultados. Aplicamos una matriz de trazabilidad entre criterio, evidencia y estado para evitar que una mejora técnica se confunda con la terminación de todo el proyecto. [1, 3]

| Criterio original | Evidencia | Determinación |
| --- | --- | --- |
| Comprensión y preparación: diccionario, calidad, transformaciones y conciliación con desconocidos. | Fases 2 y 3: 22 campos descritos; 5 065 065 registros conservados; diferencia cero en los 137 meses. | Cumplido en el alcance documentado. No acredita unicidad individual. |
| Precisión: WAPE conjunto de prueba menor que referencia, con MAE y detalle territorial. | 2025: 4,22 % frente a 6,07 %; MAE 52,87 frente a 76,10; resultados de los 25 ámbitos. | Cumplido. Hay mejora conjunta, con seis ámbitos que empeoran. |
| Incertidumbre: documentar intervalos nominales 95 % y medir cobertura y amplitud. | 2025: cobertura 296/300 y amplitud media 423,80; métodos, resultados nacionales y detalle local. | Cumplido como evaluación. No certifica calibración ni utilidad operativa. |
| Entrega: histórico y pronóstico con territorio/origen, ejemplo y manual de actualización. | Datos, predicciones e interpretación disponibles; tablero, manual y demostración aún pendientes. | Pendiente de fase 6. No declaramos terminado el proyecto. |

### 2.1. Qué implica cumplir el criterio de precisión

Cumplimos la comparación que nos propusimos: la estrategia fijada obtiene menor WAPE conjunto en la prueba principal. No significa que un modelo acierte el 95,78 % de los nacimientos, que cada territorio mejore ni que exista un ahorro de recursos. WAPE mide magnitud de error absoluto respecto al volumen; no es una tasa de clasificación correcta.

Tampoco demostramos un efecto causal o una superioridad estadística universal. La conclusión es una mejora predictiva retrospectiva en el período y condiciones evaluados. Los resultados parciales de 2026 y los seis territorios que empeoran delimitan su generalización.

## 3. Cumplimiento de los objetivos del negocio

Relacionamos la evidencia con la necesidad de anticipar volumen para la planificación materno-neonatal. Distinguimos la respuesta a la pregunta del proyecto, la mejora de precisión y el beneficio institucional. Esta revisión es una valoración académica del equipo; no representa aprobación o adopción del MINSA. [1]

| Objetivo derivado del problema | Evidencia obtenida | Cumplimiento |
| --- | --- | --- |
| Conocer la precisión de pronósticos a seis meses durante 2025. | Dos orígenes semestrales, errores por territorio/horizonte y comparación con la referencia. | Cumplido en evaluación retrospectiva. |
| Mejorar la repetición anual en el conjunto territorial. | WAPE 4,22 % frente a 6,07 %; reducción relativa 30,53 %. | Cumplido según el criterio definido. |
| Aportar una referencia de volumen para PE01 y PM02. | Conteos esperados por territorio, intervalos y errores medidos. No se observaron decisiones institucionales. | Parcial: existe un aporte informativo potencial; su utilidad real no se ha comprobado. |
| Presentar una solución que pueda consultarse y actualizarse. | Series y modelos evaluados disponibles; tablero, escenario y manual previstos para fase 6. | Pendiente de completar la entrega. |

### 3.1. Aporte a PE01 y PM02

Para PE01, el resultado puede aportar una referencia territorial al análisis del volumen y sus variaciones. Para PM02, puede servir como insumo inicial a la discusión de recursos. Ambas aplicaciones requerirían contrastar estos conteos con cartera de servicios, establecimientos, flujos de atención, cobertura y capacidad disponible. No calculamos asignaciones de personal, camas, insumos o dinero a partir del domicilio materno.

No medimos reducción de espera, desabastecimiento, costo, mortalidad ni mejora de cobertura de atención. Tampoco realizamos una validación con funcionarios responsables de planificación. Por tanto, el objetivo amplio de apoyar la gestión tiene cumplimiento parcial: se dispone de evidencia predictiva, pero su beneficio práctico permanece por comprobar.

No fijamos retrospectivamente un umbral de error aceptable para esas decisiones. Antes de un uso operativo habría que precisar qué decisión se tomará, qué consecuencias tiene sobreestimar o subestimar y qué amplitud de incertidumbre resulta tolerable.

## 3.2. Revisión del proceso y sus límites

Aplicamos revisión del proceso CRISP-DM para comprobar la coherencia entre problema, datos, tratamiento, selección y conclusión. Identificamos lo que contribuyó al resultado y lo que debe mejorarse en una nueva iteración. [4]

| Fase revisada | Aporte conservado | Límite o aprendizaje |
| --- | --- | --- |
| 1. Comprensión del negocio | Unidad departamento-mes, horizonte de seis meses, criterio de precisión y alcance de planificación. | La utilidad operativa requiere acordar una decisión y sus tolerancias con usuarios. |
| 2. Comprensión de datos | Diccionario, volumen, exploración inicial y diagnóstico de calidad. | Un diagnóstico de calidad no acredita todos los catálogos externos, cobertura o unicidad individual. |
| 3. Preparación | Reconstrucción de 402 incidencias estructurales, conteos conciliados y ventanas temporales. | Conservar registros y códigos no prueba disponibilidad del dato en cada origen pasado. |
| 4. Modelado | Búsqueda acotada, validación 2024, selección fijada y referencia de respaldo. | Quince de 26 series mostraron alertas residuales exploratorias; no se demostró ruido blanco. |
| 5. Evaluación | Prueba 2025 y contraste 2026 separados; resultados negativos y positivos documentados. | Un año principal y cinco meses de contraste limitan la evidencia de estabilidad. |

### 3.3. Disponibilidad histórica y generalización

La fuente es un corte único de mayo de 2026. No disponemos de fecha de registro ni de instantáneas que permitan reconstruir qué certificados eran observables al cierre de cada origen. Por ello el análisis es retrospectivo y condicionado al contenido del corte, aunque las historias de ajuste respeten el mes de nacimiento.

Los objetivos de 2025 y 2026 fueron construidos y verificados durante la preparación; además, existe un antecedente de modelado con validación 2024. No presentamos el trabajo como evaluación ciega o preregistrada. En esta fase conservamos la selección de la versión revisada y no la modificamos con los resultados de prueba.

La serie nacional se pronostica de forma independiente y contiene desconocidos. No aplicamos reconciliación jerárquica; la suma de pronósticos territoriales puede diferir del total nacional. Debemos mantener esta diferencia explícita al presentar los resultados.

## 4. Próximas iteraciones

Identificamos seis líneas de continuidad a partir de los resultados. Las primeras cinco son propuestas de mejora; no se aplican a la selección ya evaluada. La sexta corresponde a la entrega académica prevista. Para una nueva versión separaremos desarrollo y evaluación, sin volver a presentar 2025 como prueba nueva después de haberlo utilizado para aprender. [5]

| Prioridad / fase | Iteración propuesta | Cómo comprobarla |
| --- | --- | --- |
| Alta / fases 2 y 4 | I1. Revisar los seis ámbitos que empeoran en 2025 y el resultado nacional de 2026: cambios de nivel, patrón anual, cobertura y ventana de entrenamiento. | Fijar un nuevo protocolo y evaluarlo con meses posteriores al corte. Conservar como antecedente los errores actuales. |
| Alta / fases 2 y 3 | I2. Conservar cortes fechados y, si existen, fechas de registro y revisiones. Analizar demora de incorporación y disponibilidad histórica. | Reconstruir información disponible al origen y cuantificar revisiones entre cortes. |
| Alta / fases 4 y 5 | I3. Revisar incertidumbre, especialmente Ica y los casos fuera de banda; estudiar calibración temporal. | Separar un período para calibrar y otro para evaluar; fijar tolerancias de cobertura y amplitud antes de medirlas. |
| Media / fase 4 | I4. Estudiar estabilidad del reajuste de Ucayali y mantener alertas de convergencia. | Contrastar ajuste y precisión con otro protocolo, registrando fallos y sin borrar el respaldo observado. |
| Media / fases 3 y 4 | I5. Definir si se requiere coherencia entre pronósticos territoriales y nacional; estudiar reconciliación y desconocidos. | Comprobar las sumas y la precisión en nueva validación, sin duplicar el total nacional. |
| Siguiente fase / fase 6 | I6. Preparar tablero, demostración histórica, escenario territorial, manual e informe de entrega. | Revisar origen, territorio, horizonte, incertidumbre y actualización; proponer después validación con usuarios. |

Gersael asumirá la programación y gestión de fuentes; Mayerling, el análisis de calidad, errores e interpretación. Revisaremos conjuntamente las nuevas decisiones. Estas responsabilidades mantienen los roles acordados, sin atribuir al equipo una validación institucional que no hemos realizado.

La demostración pendiente abarcará junio–noviembre de 2026 desde el corte de mayo. Es un ejercicio histórico; para emitir un pronóstico actual de uso operativo se necesitaría una fuente actualizada y una revisión de su disponibilidad.

## 4.1. Decisión de continuidad y cierre

Consideramos justificado continuar hacia el despliegue académico. El criterio conjunto de precisión se cumple y contamos con resultados reproducibles, pero la entrega debe mostrar los territorios que empeoran, el contraste nacional desfavorable de 2026 y la incertidumbre. Esta decisión no autoriza una aplicación institucional automática ni declara completa la fase 6.

### 4.2. Programación y comprobaciones

| Programa | Función aplicada |
| --- | --- |
| evaluar.py | Reutiliza pronósticos de fase 4, reajusta configuraciones fijas, registra respaldos y calcula prueba y contraste. |
| revisar_criterios.py | Relaciona resultados con criterios y objetivos, resume familias fijadas y documenta próximas iteraciones. |
| graficar_evaluacion.py | Elabora las cuatro figuras de precisión y comportamiento temporal. |
| verificar_evaluacion.py | Recalcula métricas independientemente y reproduce los pronósticos e intervalos. |

Superamos 27 controles. Se comprobaron los 50 insumos conservados, los 156 pronósticos inmutables de fase 4, las 78 historias por origen y las 884 filas de comparación. Se reprodujeron los 442 pronósticos de selección y sus bandas, incluido el fallo y respaldo de Ucayali. Las métricas se contrastaron con sumas independientes.

La programación reutiliza la API de fase 4 y la lectura temporal de fase 3. Conservamos Python 3.9.10, NumPy 2.0.1, SciPy 1.13.1 y statsmodels 0.14.5; las figuras utilizan Matplotlib 3.9.2. No aplicamos nuevas técnicas de selección ni recalibramos los modelos con sus errores de prueba.

### 4.3. Respuesta y determinación final

Durante 2025, la estrategia territorial fijada con 2024 alcanza WAPE 4,22 % y MAE 52,87 nacimientos por territorio-mes, frente a 6,07 % y 76,10 de la referencia. La mejora relativa es 30,53 %. ETS y SARIMA aportan una mejora en los grupos territoriales que tenían asignados, aunque seis ámbitos empeoran y dos conservan la referencia.

Se cumple el objetivo informativo y el criterio de precisión en la evaluación retrospectiva. El objetivo amplio de apoyo al negocio se cumple parcialmente: falta comprobar utilidad institucional y completar tablero, escenario y manual. Las próximas iteraciones quedan identificadas sin modificar la evidencia de esta evaluación.

## Referencias

[1] IBM. IBM SPSS Modeler CRISP-DM Guide, capítulo de evaluación: contraste de resultados con criterios de éxito del negocio. https://www.ibm.com/docs/en/SS3RA7_19.0.0/pdf/ModelerCRISPDM.pdf

[2] Hyndman, R. J., y Athanasopoulos, G. Forecasting: Principles and Practice, 3.ª ed., capítulo 5: error de pronóstico, evaluación temporal e intervalos. https://otexts.com/fpp3/toolbox.html

[3] Rojas Quijano, G., y Pancca Ccalla, M. D. (2026). Informes revisados de fases 1, 2, 3 y 4 del proyecto de planificación materno-neonatal. Criterios originales, datos conciliados, selección y programación conservados en el proyecto.

[4] IBM. Review Process: revisión de actividades, decisiones y aprendizajes dentro de CRISP-DM. https://www.ibm.com/docs/en/spss-modeler/saas?topic=evaluation-review-process

[5] IBM. Determining the Next Steps: alternativas de continuidad y documentación de la evaluación. https://www.ibm.com/docs/en/spss-modeler/18.6.0?topic=evaluation-determining-next-steps

[6] Ministerio de Salud. DATOS_ABIERTOS_CNV_31052026.CSV y Diccionario de Datos – CNV, copias conservadas en el proyecto. Corte al 31/05/2026. https://www.datosabiertos.gob.pe/dataset/registros-de-nacidos-vivos-en-el-per%C3%BA-2026

[7] Rojas Paucar, W. (2026). Metodología CRISP-DM. Material del curso Data Mining, Universidad Nacional de Moquegua. Evaluación de resultados y objetivos del negocio.

Ejecución y consulta metodológica: 30 de noviembre de 2026. Todas las cifras y figuras de prueba y contraste son elaboración propia sobre los productos de preparación y la selección fijada en fase 4. No se incorporó un nuevo corte CNV ni se realizó una validación con usuarios del MINSA.
