# Informe final del proyecto

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Análisis: 30/11/2026.

## 1. Problema y propósito

La planificación materno-neonatal requiere interpretar la evolución de los nacidos vivos registrados y sus diferencias territoriales. La descripción histórica no ofrece por sí sola una referencia de seis meses con incertidumbre y comparación frente a un método sencillo. Por ello estudiamos el pronóstico mensual por domicilio materno del Perú.

La pregunta que orienta el trabajo es: ¿qué precisión alcanzan los modelos ETS y SARIMA, frente a una referencia estacional anual, al pronosticar a seis meses los nacidos vivos registrados por departamento de domicilio materno del Perú durante 2025, tras seleccionar sus configuraciones con el historial del CNV de enero de 2015 a diciembre de 2024? El corte completo llega a mayo de 2026 y permite además un contraste parcial posterior. El objetivo es desarrollar y evaluar una referencia para discutir planificación sin convertir automáticamente el conteo en demanda de establecimientos.

La fase 1 relaciona el proyecto con PM02, Gestión para la Asignación de Recursos en Salud, y PE01, Gestión Estratégica y Presupuestal. El resultado técnico es una estimación reproducible; demostrar efectos en decisiones, recursos o atención necesita información adicional y validación con usuarios. Distinguimos el cumplimiento técnico del objetivo amplio de negocio.

La unidad es el departamento-mes según domicilio materno: 24 departamentos y Callao. El modelo nacional se estima por separado e incluye los domicilios desconocidos. No representa el establecimiento del parto ni una tasa poblacional; tampoco permite deducir camas, personal o presupuesto mediante una conversión automática. No se impone que los pronósticos territoriales sumen el nacional.

Aplicamos CRISP-DM para conectar problema, datos, preparación, modelado, evaluación y entrega. Conservamos la referencia anual para comprobar si la complejidad de los modelos aporta una mejora.

## 2. Desarrollo de las seis fases

| Fase | Trabajo realizado | Producto |
| --- | --- | --- |
| 1. Negocio | Problema, objetivos, criterios, técnicas, roles y plan. | Informe y cronograma. |
| 2. Comprensión | Recolección, diccionario, descripción, exploración, calidad y volumen. | Informe de datos. |
| 3. Preparación | Selección, limpieza, construcción, integración y formato. | Panel y ventanas. |
| 4. Modelado | ETS, SARIMA, referencia, pruebas, ajuste e intervalos. | Selección y modelos. |
| 5. Evaluación | Prueba 2025, contraste 2026, criterios e iteraciones. | Métricas y continuidad. |
| 6. Despliegue | Reajuste, consulta, mantenimiento e informe final. | Tablero, manual y sustentación. |

La fase 2 identifica problemas y posibles tratamientos; la limpieza se ejecuta en fase 3. La evaluación técnica de candidatos pertenece a fase 4 y la revisión frente al problema y criterios se realiza en fase 5. Así se reconoce qué parte de la fuente es observada, transformada y evaluada.

| Responsable | Función | Seguimiento previsto |
| --- | --- | --- |
| Gersael Rojas Quijano | Gestor y programador | Versiones, reajuste, tablero y comprobaciones técnicas. |
| Mayerling Dayana Pancca Ccalla | Analista | Calidad, interpretación territorial y contraste con referencia. |
| Ambos integrantes | Conclusiones y sustentación | Revisión del informe y propuesta de próximas iteraciones. |

Conservamos el cronograma del 4 de noviembre al 4 de diciembre de 2026. Sus fechas no certifican avance real ni aprobación de los productos. Las iteraciones propuestas se distinguen de los análisis ejecutados.

## 3. Fuente, calidad y preparación

El CSV CNV contiene 5 065 065 registros, 22 campos y 137 meses de enero de 2015–mayo de 2026. Conservamos el original de 857 244 174 bytes con SHA-256. Representa nacidos vivos registrados, no necesariamente todos los nacimientos ni la demanda de un hospital.

Describimos tipos, dominios, completitud, distribución temporal y territorial. En preparación reparamos lógicamente 402 incidencias de separador no escapado en ocupación. No eliminamos, deduplicamos ni imputamos registros para modificar el volumen. Las transformaciones conservan el total y documentan las decisiones.

| Resultado | Volumen |
| --- | --- |
| Registros conservados | 5 065 065 |
| Domicilio conocido | 5 055 884 |
| Domicilio desconocido, separado | 9 181 |
| Panel territorial | 25 × 137 = 3 425 filas |
| Panel nacional con desconocidos | 137 filas |
| Historia de consulta en dos niveles | 3 562 filas |

Comprobamos continuidad mensual, unicidad territorio-mes, dominios y conservación de conteos. El panel nacional mantiene los desconocidos separado del territorial. Un mes no disponible no se convierte en cero.

La instantánea única carece de fechas de inscripción y versiones anteriores. No puede reconstruirse qué certificados estaban disponibles en cada origen histórico. Es una evaluación retrospectiva de este archivo, no una prueba prospectiva de disponibilidad real.

## 4. Modelado y diseño temporal

Comparamos seis configuraciones ETS, ocho SARIMA y REF_12. ETS suaviza componentes; SARIMA modela dependencias y errores con diferenciación y estacionalidad anual; REF_12 repite el mismo mes del año anterior. El escalado se calcula con la historia de cada origen.

| Etapa | Origen e historia | Uso |
| --- | --- | --- |
| Selección | Dic. 2023: 108 meses; jun. 2024: 114. | Dos horizontes de seis meses de 2024. |
| Prueba | Dic. 2024: 120; jun. 2025: 126. | Dos horizontes de seis meses de 2025. |
| Contraste | Dic. 2025: 132 meses. | Enero–mayo 2026, cinco pasos. |
| Demostración | Mayo 2026: 137 meses. | Junio–noviembre sin objetivos. |

Elegimos configuraciones con 2024 y las mantenemos después. Actualizar parámetros no significa repetir selección. La selección territorial final conserva doce ETS, once SARIMA y dos referencias; el nacional usa ETS. Cajamarca conserva REF_12 por falta de mejora y Cusco por fallo del reajuste final del candidato.

La regla ante fallo de ajuste o intervalo aplica REF_12 y conserva la causa. Calculamos intervalos nominales de 95 % mediante simulación condicional ETS, predicción condicional SARIMA y diferencias estacionales de referencia. ETS utiliza 2 000 simulaciones con semilla registrada.

WAPE = 100 × suma de errores absolutos / suma de observados. MAE = suma de errores absolutos / número de observaciones. Cobertura = porcentaje dentro del intervalo; amplitud = promedio del límite superior menos inferior. El conjunto 2025 comprende 300 territorio-mes; las doce observaciones nacionales se evalúan aparte.

## 5. Resultados de evaluación

| Período y nivel | WAPE modelo | WAPE ref. | MAE modelo / ref. |
| --- | --- | --- | --- |
| 2025 · territorial | 4,22 % | 6,07 % | 52,87 / 76,10 |
| 2025 · nacional | 1,26 % | 3,59 % | 396,12 / 1 127,25 |
| Ene–may 2026 · territorial | 3,48 % | 4,38 % | 44,43 / 55,93 |
| Ene–may 2026 · nacional | 1,77 % | 1,01 % | 568,05 / 323,20 |

El WAPE territorial 2025 se reduce 30,53 % respecto de referencia. El volumen territorial conocido es 375 921 y el nacional 376 837, con 916 desconocidos. No sumamos niveles. La reducción del error no equivale a una reducción en costos o problemas de atención.

Mejoran 17 ámbitos, empeoran seis y dos igualan. Los desfavorables son Arequipa, Ica, Loreto, San Martín, Tumbes y Ucayali; Cajamarca y Cusco igualan. El nacional empeora y subestima los cinco meses del contraste 2026. Ucayali usa REF_12 por fallo de reajuste en ese origen.

Los intervalos territoriales contienen 296/300 observaciones, 98,67 %, con amplitud media 423,80; la referencia alcanza 99,33 % con amplitud 676,13. Áncash enero, Ica enero y marzo y Tacna enero quedan sobre la banda. Esa cobertura no acredita por sí sola utilidad o calibración.

Los objetivos ya se habían preparado y revisado y existe un antecedente de modelado. No afirmamos prueba ciega ni preregistro. Conservamos la separación temporal y selección fija; tampoco comparamos grupos territoriales diferentes para declarar superioridad universal de una familia.

## 6. Entrega y demostración

Disponemos de 26 modelos reajustados con 137 meses y 156 pronósticos para junio–noviembre de 2026. Los ajustes terminan sin nuevos respaldos: trece ETS contando el nacional, once SARIMA y dos REF_12. Los modelos de evaluación anteriores permanecen separados.

![Figura 1. Demostración nacional y de Moquegua, con observado hasta mayo de 2026.](graficos/demostracion_nacional_moquegua.png)

La consulta muestra histórico, territorio, origen, intervalos y referencia, además de períodos evaluados y exportación CSV. Moquegua suma 823,3 nacimientos esperados en seis meses. El manual explica uso y actualización por versiones. La demostración conserva su origen histórico; no es un pronóstico actual al 30 de noviembre.

## 7. Cumplimiento y conclusiones

| Criterio | Determinación |
| --- | --- |
| C1 · Datos y preparación | Cumplido en descripción, calidad, panel y trazabilidad. |
| C2 · Precisión | Cumplido en WAPE territorial conjunto 2025 frente a referencia. |
| C3 · Incertidumbre | Documentada y medida; sin garantía de calibración futura. |
| C4 · Entrega académica | Cumplido: tablero, ejemplo, manual, informe y sustentación. |
| Objetivo amplio de negocio | Parcial: no se midió impacto ni validación con funcionarios. |

El trabajo responde a la pregunta de precisión en el alcance retrospectivo: la estrategia mejora el error territorial conjunto 2025 y ofrece intervalos y resultados locales revisables. El contraste nacional y seis territorios desfavorables impiden extender esa conclusión a cualquier ámbito o período.

La entrega académica de CRISP-DM queda completa y reproducible. Siguen abiertas la revisión local, demora y disponibilidad del registro, calibración, estabilidad de Ucayali y necesidad de reconciliación entre niveles. Son propuestas de futuras iteraciones, no modificaciones aplicadas a los resultados.

Demostrar valor institucional exige acordar una decisión, horizonte, tolerancias y medida de utilidad con usuarios. Un pronóstico actual necesita fuente nueva y versión controlada del panel. El resultado presente es una referencia académica de conteos registrados, con evidencia técnica y límites explícitos.

## 8. Productos y referencias

| Carpeta | Contenido |
| --- | --- |
| Fase_01_Comprension_Negocio | Informe y cronograma XML/PDF de seis fases. |
| Fase_02_Comprension_Datos | Diccionario, descripción, gráficos, calidad y volumen. |
| Fase_03_Preparacion_Datos | Preparación, conservación de registros, panel y ventanas. |
| Fase_04_Modelado | Informe, modelos, selección, consulta y guía de pruebas. |
| Fase_05_Evaluacion | Informe, métricas, criterios e iteraciones. |
| Fase_06_Despliegue | Tablero, modelos de demostración, CSV, manual y sustentación. |

Los PDF permiten revisar y los Word editar. Markdown y TXT conservan decisiones para futuros contextos. La programación entregada trata datos, modelado, evaluación y consulta; los generadores documentales y pruebas temporales quedan fuera de la entrega.

Referencias metodológicas: IBM, CRISP-DM, despliegue: https://www.ibm.com/docs/en/spss-modeler/18.6.0?topic=deployment-overview ; guía en español: https://public.dhe.ibm.com/software/analytics/spss/documentation/modeler/14.2/es/CRISP-DM.pdf . Fuente empírica: CNV, DATOS_ABIERTOS_CNV_31052026.CSV, conservada en Datos/Originales. Evidencias propias: informes, contratos y tablas de las fases 2–6.

Cada resultado puede contrastarse con contratos, configuraciones y CSV de su fase. El contrato de demostración conserva los insumos y cada modelo; el manifiesto de despliegue identifica la integridad de los productos de fase 6.
