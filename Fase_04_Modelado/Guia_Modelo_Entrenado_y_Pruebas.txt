# Guía del modelo entrenado y sus pruebas

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Revisión integral: 07/12/2026.

## 1. Qué modelo hemos terminado

El modelo recibe la historia mensual de nacidos vivos registrados de un territorio y estima seis meses siguientes, con intervalos nominales del 95 %. La comparación de ETS, SARIMA y REF_12 permite elegir una configuración apropiada para cada serie.

El trabajo está organizado como un conjunto de 26 modelos: 25 ámbitos territoriales, incluidos Callao y los 24 departamentos, y un modelo nacional independiente. Cada ámbito conserva la configuración elegida en fase 4. No imponemos un único modelo a todo el país.

| Componente | Qué significa en nuestro trabajo |
| --- | --- |
| Datos de entrada | Serie mensual del territorio: mes y número de nacidos vivos registrados. El código identifica la serie. |
| Referencia anual | Repite el valor del mismo mes del año anterior; sirve para comparar y como respaldo. |
| ETS | Representa nivel, tendencia y patrón anual, actualizados con la historia. Se conserva en doce territorios. |
| SARIMA | Representa relaciones mensuales y anuales y diferencias de la serie. Se conserva en once territorios. |
| Dos referencias | Cajamarca y Cusco conservan la referencia por la regla de selección o respaldo fijada. |
| Modelo nacional | ETS_M_A_M estima el total nacional de manera independiente. No debe sumarse a los territorios. |

Los artefactos de esta fase contienen 120 meses de historia, hasta diciembre de 2024, y reproducen enero–junio de 2025. Los artefactos finales de la fase 6 contienen 137 meses, hasta mayo de 2026, y generan junio–noviembre de 2026. Esta separación permite revisar la prueba y consultar la actualización sin confundir sus orígenes.

Un conteo decimal es un valor esperado; mantenemos los decimales para calcular el error. Los límites expresan incertidumbre nominal, no mínimos o máximos garantizados. El análisis por domicilio materno ofrece una referencia territorial para planificar servicios y recursos.

## 2. Ejemplo completo: Moquegua

Moquegua conserva SARIMA_02: orden (1,1,0)(0,1,1)12. La configuración incluye una dependencia autorregresiva mensual, una diferencia ordinaria, una diferencia anual y un término de media móvil estacional. El período 12 representa el ciclo anual de la serie mensual.

Este modelo fue elegido comparando configuraciones en 2024; después se reajustó hasta diciembre de ese año. La tabla muestra sus pronósticos emitidos para el primer semestre de 2025 y las observaciones utilizadas posteriormente para comprobarlos.

| Mes | Pronóstico | Límite inferior | Límite superior | Observado |
| --- | --- | --- | --- | --- |
| 2025-01 | 171,14 | 132,16 | 210,12 | 171 |
| 2025-02 | 155,71 | 110,20 | 201,21 | 159 |
| 2025-03 | 177,24 | 122,99 | 231,49 | 172 |
| 2025-04 | 166,62 | 105,95 | 227,29 | 172 |
| 2025-05 | 153,11 | 86,25 | 219,96 | 171 |
| 2025-06 | 152,57 | 80,20 | 224,94 | 141 |

Para enero de 2025 el pronóstico fue 171,14 nacidos vivos registrados, aproximadamente 171 para su presentación. El intervalo nominal abarca de 132,16 a 210,12. El conteo observado se incorpora después, al evaluar; no se usó como entrada para emitir ese pronóstico.

Los seis meses se producen desde un mismo origen. La estimación de junio no incorpora enero–mayo del propio horizonte. Para evaluar julio–diciembre de 2025 actualizamos los parámetros de la misma configuración con la historia ya transcurrida hasta junio.

En todo 2025, Moquegua obtuvo WAPE 5,26 % y MAE 8,08 nacimientos por mes. Su referencia obtuvo WAPE 11,56 %. Esta mejora es un resultado local de prueba; no garantiza igual precisión en cualquier período. La amplitud media de los intervalos fue 111,73 nacimientos y debe leerse junto con el error puntual.

## 3. Cómo abrir y consultar el modelo

Abrimos Consultar_modelo.cmd dentro de Fase_04_Modelado. Aparece la lista de códigos, territorios y configuraciones. Escribimos 18 o Moquegua para consultar el ejemplo; PE o Perú para el total nacional. Escribimos 0 para salir.

La consulta carga el modelo guardado, comprueba su huella y vuelve a generar los seis pronósticos y sus intervalos con la semilla registrada. Contrasta los resultados con los emitidos originalmente. No entrena una nueva configuración ni modifica los datos o la evaluación.

| Elemento de la consulta | Cómo lo interpretamos |
| --- | --- |
| Modelo | Configuración realmente conservada para el ámbito. |
| Entrenamiento y origen | Historia utilizada y último mes que puede entrar al ajuste. |
| Pronóstico | Cantidad esperada de nacidos vivos registrados para ese mes. |
| LI 95 y LS 95 | Límites nominales de incertidumbre, expresados en nacimientos. |
| Observado | Conteo conocido después y utilizado para evaluar el horizonte. |
| WAPE de prueba | Error absoluto acumulado como porcentaje del volumen observado durante 2025. |
| MAE de prueba | Error absoluto medio en nacimientos por mes. |
| Resultado a revisar | Indica si ese ámbito empeora frente a la referencia en prueba o contraste. |

También podemos usar: Consultar_modelo.cmd --territorio Moquegua. La opción --listar muestra los ámbitos; --json permite consultar los datos estructurados. --solo-consulta lee los resultados almacenados sin cargar las bibliotecas científicas y se identifica como consulta, no como reproducción del modelo.

En este equipo, el acceso utiliza .venv_modelo, un entorno local del proyecto. Sus bibliotecas científicas se han preparado a partir de las versiones ya utilizadas. Python, NumPy y pandas deben conservar las versiones registradas. Para otro equipo se instalan los requisitos del proyecto en un entorno propio; la carpeta virtual local no sustituye ese procedimiento.

## 4. Qué pruebas hemos realizado

Repetimos las 29 comprobaciones de fase 4 y las 27 de fase 5 sobre una copia de los productos entregados. La evaluación conserva los orígenes temporales y la selección fijada. La revisión incluye reproducción de modelos, pronósticos, intervalos y la aplicación de respaldos.

| Área comprobada | Evidencia |
| --- | --- |
| Construcción y selección | 26 modelos, 15 opciones por serie y 780 ajustes de validación registrados. Elegibilidad y selección reconstruidas. |
| Reproducción de fase 4 | 156 pronósticos e intervalos emitidos desde los modelos guardados; parámetros e historias contrastados. |
| Prueba y contraste de fase 5 | 442 observaciones de selección, con referencia comparable; métricas recalculadas independientemente. |
| Separación temporal | Historias limitadas al origen; rechazo de datos futuros, duplicados, meses ausentes y conteos no válidos. |
| Respaldos | Cusco conserva la referencia en fase 4. Ucayali aplica referencia en el contraste de 2026 por fallo de reajuste. |
| Integridad | Huellas de configuraciones, modelos e insumos conservadas. La consulta no cambia las decisiones. |

El WAPE conjunto territorial de prueba durante 2025 fue 4,22 %, frente a 6,07 % de la referencia. El criterio de precisión del proyecto se cumple. La selección mejora en 17 ámbitos, empeora en seis e iguala en dos. Estos resultados forman parte de la conclusión y permanecen visibles.

La comprobación de funcionamiento no implica precisión perfecta. Hay límites de incertidumbre y de generalización: el modelo nacional empeora en el contraste parcial de 2026 y existen alertas residuales y bandas amplias. No modificamos los modelos con esos errores para presentar después la misma prueba como si fuera nueva.

## 5. Estado actual de los modelos y la entrega

| Elemento | Estado y alcance |
| --- | --- |
| Modelo de fase 4 | Construido, entrenado, guardado y reproducible para el diseño definido. Incluye referencia, ETS, SARIMA y selección por ámbito. |
| Evaluación de fase 5 | Prueba 2025 y contraste parcial 2026 ejecutados y comprobados. Criterios, límites e iteraciones documentados. |
| Consulta entendible | Acceso por territorio, explicación del modelo, seis pronósticos e interpretación de campos y métricas. |
| Fase 6 | Completada: modelos actualizados hasta mayo de 2026, tablero, ejemplo territorial, manual, informe final y sustentación. |
| Uso institucional | Uso previsto: apoyar el análisis y la planificación territorial de servicios materno-neonatales. |

Las fases 4 y 5 dejan una selección y una evaluación reproducibles. La fase 6 utiliza esa selección para actualizar los parámetros y presentar los pronósticos de forma consultable. Los resultados de prueba siguen disponibles para comparar la estrategia con la referencia.

Para ver el modelo final abrimos Abrir_proyecto.cmd en la raíz. Para estudiar el modelo utilizado en la prueba abrimos Consultar_modelo.cmd en la fase 4. El recorrido Ejecutar_fases.cmd reúne las tablas y las comprobaciones de las seis fases.

Conservamos los roles del equipo: Gersael, gestor y programador; Mayerling, analista de datos. La interpretación de los resultados y las decisiones de continuidad se revisan conjuntamente.

### Documentos de respaldo

Informes de las fases 4 y 5, selección fijada, reportes de parámetros, métricas y verificaciones técnicas del proyecto. Esta guía explica los productos ya construidos y evaluados; no añade una nueva selección de modelos ni una nueva fase.
