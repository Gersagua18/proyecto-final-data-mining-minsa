# Métodos y programación de la fase 5

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.
30 de noviembre de 2026. Proyecto de planificación materno-neonatal del MINSA.

1. Evaluar los resultados
Método: evaluación temporal fuera de la selección. Conservamos la asignación de modelos de fase 4, elegida con validación 2024. No buscamos nuevos modelos con 2025. Reutilizamos los pronósticos guardados para enero-junio de 2025; para julio-diciembre reajustamos la misma configuración con historia hasta junio de 2025. El contraste enero-mayo de 2026 usa historia hasta diciembre de 2025 y no sustituye la prueba principal.
La API de ajuste recibe solo historia, configuración y origen. Los objetivos se comparan después de producir el horizonte. Si el ajuste o los intervalos fallan, aplicamos la referencia anual y registramos la causa. Esto ocurrió en Ucayali para el contraste de 2026, sin cambiar su configuración fija SARIMA_03.

2. Medir precisión
MAE = suma de errores absolutos / número de observaciones. Se expresa en nacimientos.
WAPE (%) = 100 * suma de errores absolutos / suma de conteos observados. Se expresa en porcentaje del volumen.
Mejora relativa (%) = 100 * (WAPE referencia - WAPE selección) / WAPE referencia.
Usamos WAPE conjunto territorial porque ese fue el criterio de fase 1. No promediamos porcentajes departamentales ni sumamos el total nacional a sus componentes. Mostramos el detalle territorial porque la ponderación por volumen puede ocultar problemas locales.
Resultados principales de 2025: WAPE 4,219365 % frente a 6,073351 %, MAE 52,871599 frente a 76,103333. Mejoran 17 ámbitos, empeoran seis e igualan dos. Nacional, por separado: WAPE 1,261417 % frente a 3,589616 %.

3. Analizar error firmado
Método: sesgo relativo = 100 * suma(pronóstico-observado) / suma(observado).
Positivo significa sobreestimación; negativo, subestimación. Es una medida descriptiva para entender dirección, sin modificar la selección ni sustituir MAE/WAPE. Su compensación entre territorios no elimina el error absoluto. En nacional 2025 el sesgo es -1,161596 %.

4. Evaluar incertidumbre
Conservamos los intervalos nominales 95 % de fase 4. Referencia: aproximación normal con RMSE de diferencias anuales; ETS: 2 000 trayectorias condicionales con semilla; SARIMA: distribución predictiva gaussiana. Los límites se restringen a conteos no negativos y a contener el punto.
Cobertura (%) = 100 * observaciones dentro de la banda / n.
Amplitud media = suma(límite superior-límite inferior) / n.
Amplitud relativa (%) = 100 * suma de anchuras / suma de observaciones.
En 2025 la selección territorial cubre 296/300 (98,666667 %), con amplitud media 423,795006 nacimientos. Ica cubre 10/12 y hay otros casos fuera de banda en Áncash y Tacna. No establecemos retrospectivamente un umbral de calibración o amplitud aceptable; los resultados no equivalen a certificación de cobertura futura.

5. Contrastar un período posterior
Método: contraste temporal secundario con los cinco meses observados de 2026. No incorporamos junio ni meses futuros vacíos. Territorial: WAPE 3,475980 % frente a 4,375254 %. Nacional empeora: 1,772533 % frente a 1,008506 % de la referencia. Este hallazgo limita la generalización y no se oculta ni se usa para reemplazar el criterio principal de 2025.

6. Revisar los criterios de éxito
Método: matriz de trazabilidad entre criterio original, evidencia y estado. Revisamos los cuatro criterios de fase 1:
- Comprensión y preparación: cumplido en el alcance documentado; diccionario, calidad y conservación de registros.
- Precisión: cumplido en el conjunto de prueba 2025; la mejora no alcanza a todos los territorios.
- Incertidumbre: cumplido como medición y documentación; se revisan conjuntamente cobertura y amplitud en el seguimiento.
- Entrega: cumplida en fase 6; tablero, demostración, ejemplo territorial y manual disponibles.
No creamos porcentajes de éxito adicionales después de observar resultados.

7. Determinar cumplimiento del negocio
Método: relacionar resultados con la pregunta y el uso previsto, separando evidencia predictiva de impacto institucional. La precisión queda medida y mejora la referencia conjunta. Los pronósticos aportan una base cuantitativa para analizar necesidades y orientar la planificación relacionada con PE01 y PM02. El seguimiento propone revisar su aplicación con los usuarios de planificación.

8. Revisar el proceso
Método: revisión CRISP-DM de problema, datos, preparación, modelos y evaluación. La conciliación conserva 5 065 065 registros, pero el corte único de mayo de 2026 no prueba disponibilidad real en los orígenes históricos. Los objetivos fueron construidos/verificados antes; no es evaluación ciega o preregistrada. La selección de esta versión permanece fija durante la prueba. Los pronósticos nacionales y territoriales son independientes y no se reconcilian.

9. Identificar próximas iteraciones
Método: priorización por hallazgo, fase que debe revisarse, responsables y verificación futura.
I1: revisar seis territorios desfavorables y nacional 2026 con un nuevo protocolo.
I2: conservar cortes y estudiar demora/revisiones de registro.
I3: revisar incertidumbre y calibrar con un período separado.
I4: estudiar estabilidad del reajuste de Ucayali sin borrar el respaldo.
I5: definir necesidad de reconciliación y tratamiento de desconocidos.
I6: entrega completada; revisar la consulta con usuarios e incorporar nuevas versiones de datos.
Las mejoras que utilicen lo aprendido de 2025 requieren nueva validación y prueba; 2025 no puede presentarse otra vez como prueba nueva. Las cinco primeras son propuestas, no cambios aplicados en esta fase.

10. Decisión de continuidad
La fase 6 completa la entrega con resultados, fechas y métodos identificados. La demostración junio-noviembre de 2026 desde corte mayo identifica su origen y horizonte para interpretar los resultados de ese período. Los pronósticos por domicilio materno aportan una base cuantitativa para orientar la planificación de servicios, capacidad, personal y presupuesto.

11. Programación y comprobación
- evaluar.py ejecuta prueba/contraste, registra modelos aplicados y obtiene las métricas.
- revisar_criterios.py organiza evidencia, criterios, objetivos e iteraciones y resume familias ya fijadas.
- graficar_evaluacion.py produce cuatro figuras.
- verificar_evaluacion.py contrasta datos y métricas sin reutilizar sus resultados calculados, reproduce 442 pronósticos e intervalos y comprueba el respaldo observado.
Se aprobaron 27 controles; las 50 entradas conservan sus huellas y los 156 pronósticos previos no se modificaron. La configuración fijada permanece idéntica. Las versiones y comandos están en LEEME.txt.

Fuentes
IBM, CRISP-DM Guide, evaluación y próximos pasos: https://www.ibm.com/docs/en/SS3RA7_19.0.0/pdf/ModelerCRISPDM.pdf
Hyndman y Athanasopoulos, Forecasting: Principles and Practice, capítulo 5: https://otexts.com/fpp3/toolbox.html
Criterios y productos revisados de las fases 1 a 4 del proyecto. El informe incluye las referencias específicas de revisión del proceso y continuidad.

Revisión integral: 07/12/2026. Se mantiene el corte CNV de mayo de 2026.
