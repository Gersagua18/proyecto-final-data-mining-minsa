# Maternidad adolescente en el Perú: evolución departamental y proyección para 2026

Proyecto académico de Data Mining. A partir del Certificado de Nacido Vivo (CNV) del MINSA, estimamos cuántos nacimientos de madres de **10 a 19 años** se registrarán en cada departamento del Perú al cierre de 2026. El análisis histórico distingue los grupos de 10–14 y 15–19 años. El pronóstico territorial cubre el grupo completo.

**Resultado de trabajo.** Con datos hasta mayo, el cierre nacional estimado es de **44 198 nacimientos**: 18 809 registrados y 25 389 previstos de junio a diciembre. Para cada territorio se eligió entre ETS, SARIMA y la referencia estacional `REF_12`. En la evaluación de 2021–2025, el error ponderado de los siete meses pronosticados fue **8,25 %**. [Contexto y problemática](CONTEXTO_PROYECTO.md) · [Informe de las seis fases del piloto](Piloto_10_19/Resultados.md) · [Resultados por territorio y estrategia](Piloto_10_19/comparacion_ets_sarima.csv)

**Integrantes:** Gersael Rojas Quijano (gestor y programador) y Mayerling Dayana Pancca Ccalla (analista). Universidad Nacional de Moquegua, Ingeniería de Sistemas e Informática, curso Data Mining, VII ciclo. Docente: Wildon Rojas Paucar.

## Fase 1. Comprensión del negocio

El informe desarrolla la problemática territorial, la decisión que se propone tomar en mayo, los criterios de éxito y el plan de las seis fases. [Informe en PDF](Fase_01_Comprension_Negocio/Informe_Fase_01_Comprension_del_Negocio_MINSA.pdf) · [Versión editable en Word](Fase_01_Comprension_Negocio/Informe_Fase_01_Comprension_del_Negocio_MINSA.docx) · [Cronograma de Microsoft Project](Fase_01_Comprension_Negocio/cronograma/Cronograma_final.mpp)

## Material de referencia heredado de main

El [piloto de maternidad adolescente](Piloto_10_19/Resultados.md) incluye las seis fases, la validación histórica y el pronóstico 2026. Las instrucciones que siguen corresponden a los materiales heredados del proyecto original de todas las edades maternas.

### Revisión integral — 7 de diciembre de 2026

Revisamos la fuente completa, las series preparadas, los modelos, las métricas, el tablero, el cronograma y los documentos. Los hallazgos, correcciones y comprobaciones están en [Informe de revisión integral](Revision_Integral_20261207/Informe_Revision_Integral_MINSA.md). Los nueve informes y guías PDF/Word/MD/TXT corresponden a esta revisión.

## Continuar el proyecto con todo el contexto

Para continuar esta rama, consulta el [contexto de maternidad adolescente](CONTEXTO_PROYECTO.md). El [historial del proyecto original](CONTEXTO_COMPLETO_DEL_CHAT.md) documenta las decisiones de la versión anterior.

## Ejecutar la demostración fase por fase

En Windows, abre **Ejecutar_fases.cmd**, elige un territorio (Enter para Moquegua) y pulsa Enter para avanzar. Requiere el entorno Python de [Reproducir los modelos](#reproducir-los-modelos).

El recorrido presenta tablas técnicas y genera una carpeta con los resultados de la consulta.

| Fase | Tablas y comprobaciones |
| --- | --- |
| 1. Comprensión del negocio | Unidad, horizonte, particiones, criterio de éxito y responsables. |
| 2. Comprensión de los datos | Volumen y cobertura, calidad de las 22 variables, mini diccionario original, estadísticos, alertas IQR, evolución anual y patrón mensual de entrenamiento. |
| 3. Preparación de los datos | Reglas de limpieza y afectados, balance de registros, volumen antes y después, selección de columnas, conciliación recalculada de 137 meses, controles de la serie, diccionarios del panel de 6 columnas y de las entradas de 8 columnas. |
| 4. Modelado | Los 15 candidatos ordenados por desempeño, ejecuciones válidas y fallidas, selección y respaldo, componentes ETS/SARIMA, parámetros, residuos y reproducción de enero-junio de 2025. |
| 5. Evaluación | Los 12 errores mensuales de 2025, WAPE, MAE, RMSE, sesgo, cobertura y amplitud recalculados; comparación con REF_12, modelo aplicado por origen y criterios de éxito. |
| 6. Despliegue | Ficha del ajuste de mayo de 2026, seis pronósticos reproducidos, intervalos y referencia, resumen puntual, parámetros finales y entrega comprobada. |

Desde PowerShell, en la raíz:

    .\Ejecutar_fases.cmd --territorio Moquegua --pausa
    .\Ejecutar_fases.cmd --territorio PE
    .\Ejecutar_fases.cmd --listar

Cada consulta genera una subcarpeta nueva en **Repeticiones/Recorridos/**:

- **informe.html**: todas las tablas, con navegación por fase y enlaces a CSV.
- **f01_*.csv ... f06_*.csv**: tablas completas para Excel; la consola muestra una vista abreviada de las extensas.
- **f03_serie_preparada.csv**: las 137 filas del ámbito elegido.
- **f03_entradas_demostracion.csv**: las seis entradas futuras con origen, horizonte y rezago anual.
- **resumen.txt**: lectura completa de las tablas.
- **ejecucion.json**: ámbito, métodos, fuentes y huellas de los insumos consultados.
- **manifiesto_salida.json**: huellas de los archivos generados.

Para escoger otra carpeta nueva o mostrar solo la consola:

    .\Ejecutar_fases.cmd --territorio Moquegua --salida .\Repeticiones\Recorridos\mi_revision
    .\Ejecutar_fases.cmd --territorio Moquegua --sin-exportar

La carpeta de salida debe ser nueva. Dentro del proyecto se usa una subcarpeta de Repeticiones, excluida de Git.

Las cifras de calidad y limpieza proceden de las evidencias entregadas de fases 2 y 3. El recorrido recalcula controles de los agregados y métricas de evaluación, y reproduce los modelos guardados de fases 4 y 6. Repetir el perfilado y la preparación desde los registros requiere el CSV original.

**Interpretación de los conteos:** las 402 reconstrucciones estructurales son interpretaciones de lectura; los 9.181 domicilios desconocidos se conservan. Los espacios detectados en campos excluidos del panel no equivalen a celdas limpiadas. Los intervalos de junio-noviembre de 2026 son nominales y el horizonte no tiene observados en esta fuente.


## Abrir la aplicación

Descarga o clona el repositorio y abre **[Fase_06_Despliegue/tablero/index.html](Fase_06_Despliegue/tablero/index.html)** en Chrome o Edge. En Windows puedes abrir `Abrir_proyecto.cmd`. El tablero funciona sin servidor y sin conexión a Internet; no necesita Python. Abrir el HTML dentro de la vista de archivos de GitHub muestra su código: para utilizarlo debes descargarlo con el resto de la carpeta.

El corte es **mayo de 2026**. Los seis meses de junio–noviembre de 2026 constituyen una demostración histórica: no tienen observaciones en esta fuente. La consulta distingue esa demostración de la prueba de 2025 y el contraste parcial de enero–mayo de 2026.

## Contenido

| Carpeta | Contenido |
| --- | --- |
| Fase_01_Comprension_Negocio | Problema, objetivos, criterios, responsables y cronograma MPP/XML/PDF para Project. |
| Fase_02_Comprension_Datos | Diccionario, descripción, exploración, calidad y volumen. |
| Fase_03_Preparacion_Datos | Selección, limpieza, construcción, integración y formato; panel y ventanas temporales. |
| Fase_04_Modelado | Técnicas, diseño de pruebas, modelos, selección fija y evaluación técnica. |
| Fase_05_Evaluacion | Prueba 2025, contraste parcial 2026, criterios e iteraciones propuestas. |
| Fase_06_Despliegue | Consulta local, modelos reajustados, manual, informe final y sustentación. |

- [Explicación de la fase 4 y cómo ejecutar el modelo](Fase_04_Modelado/explicacion/README.md)
- [Informe de fase 6](Fase_06_Despliegue/Informe_Fase_06_Despliegue_MINSA.pdf)
- [Informe final del proyecto](Fase_06_Despliegue/Informe_Final_Proyecto_MINSA.pdf)
- [Manual de uso y actualización](Fase_06_Despliegue/Manual_Uso_y_Actualizacion_MINSA.pdf)
- [Sustentación PDF](Fase_06_Despliegue/Sustentacion_Proyecto_MINSA.pdf) y [PowerPoint editable](Fase_06_Despliegue/Sustentacion_Proyecto_MINSA.pptx)

Los informes también están en Word, Markdown y TXT. Los contratos conservan las huellas de la ejecución original y distinguen las revisiones posteriores del código. Los manifiestos identifican los productos vigentes. `CONTEXTO_PROYECTO.md` reúne decisiones y antecedentes para continuar el trabajo.

## Datos del proyecto

La fuente CNV contiene 5 065 065 registros y 22 campos, de enero de 2015 a mayo de 2026. Se conservan 137 meses por serie, 25 ámbitos territoriales y una serie nacional independiente. Los 9 181 domicilios desconocidos se incluyen en el nacional y se contabilizan aparte del panel territorial conocido.

El repositorio incluye datos agregados, modelos, resultados e informes. El CSV original de 857 244 174 bytes se conserva localmente y **no se versiona** aquí. Su procedencia, enlace y huella están en [Datos/Originales/README.md](Datos/Originales/README.md) y [Procedencia_CNV.json](Datos/Documentacion/Procedencia_CNV.json). El original es necesario para repetir desde la fuente las fases 2 y 3, usando --salida con una carpeta nueva; no hace falta para abrir el tablero ni para verificar los modelos guardados. Tampoco se sube el entorno virtual de esta computadora.

La distribución por domicilio materno permite estudiar la evolución territorial de los nacimientos registrados. Los pronósticos aportan una base cuantitativa para orientar la planificación de servicios materno-neonatales, capacidad, personal y presupuesto. Los resultados nacionales y territoriales se interpretan por separado.

## Resultados principales

En la prueba de 2025, el WAPE territorial conjunto es 4,22 % frente a 6,07 % de la referencia anual. Mejoran 17 ámbitos, seis empeoran y dos igualan. El contraste nacional de enero–mayo de 2026 es desfavorable: 1,77 % frente a 1,01 %. La cobertura territorial de 2025 es 98,67 %, con amplitud media de 423,80 nacimientos; el nivel nominal no garantiza calibración futura.

La demostración dispone de 26 modelos reajustados con 137 meses y 156 pronósticos. Se conservan selección y resultados anteriores por separado. Las verificaciones reproducen los modelos y sus intervalos, recorren las 78 combinaciones del tablero y contrastan los nueve documentos. Los registros de la revisión están en `Revision_Integral_20261207/` y las verificaciones de despliegue, en `Fase_06_Despliegue/resultados/`.

La evaluación es retrospectiva con un único corte, sin fechas de inscripción ni instantáneas históricas; no se afirma prueba ciega o preregistro. La entrega reúne modelos, informes y una aplicación de consulta como base para analizar necesidades y apoyar la planificación de servicios materno-neonatales.

## Reproducir los modelos

El entorno original usa Python 3.9.10 y las versiones exactas de `requirements.txt`. En otra computadora crea un entorno propio; no copies `.venv_modelo`. Desde la raíz, con el intérprete de esa versión:

```powershell
python -m venv .venv_modelo
./.venv_modelo/Scripts/python.exe -m pip install -r requirements.txt
./.venv_modelo/Scripts/python.exe -B Fase_06_Despliegue/programacion/verificar_despliegue.py
```

El último comando reproduce 156 puntos e intervalos desde los artefactos guardados y comprueba sus insumos; no reentrena. Solo carga modelos pertenecientes a esta entrega, comprobados mediante sus huellas.

Para repetir el reajuste completo, usa una carpeta nueva, conservando la demostración entregada:

```powershell
./.venv_modelo/Scripts/python.exe -B Fase_06_Despliegue/programacion/generar_demostracion.py --proyecto . --ventana DEMO2026 --salida ./Repeticiones/DEMO2026_revision
./.venv_modelo/Scripts/python.exe -B Fase_06_Despliegue/programacion/generar_tablero.py --proyecto . --fase6 ./Repeticiones/DEMO2026_revision
```

Para que sus enlaces documentales funcionen, copia también los informes de fase 6 a la carpeta de repetición. Una actualización con otra fuente requiere repetir calidad/preparación, registrar un nuevo corte y ventana y revisar las comprobaciones esperadas; cambiar la fecha del tablero no genera un pronóstico actual.

## Colaboración

El repositorio es privado. Su propietario puede invitar a otra persona desde la configuración de acceso de GitHub. Esa persona necesitará su propia cuenta y aceptar la invitación. Después podrá descargar el proyecto, consultar los informes y crear ramas para sus cambios. Las invitaciones se gestionan por separado; no se han enviado invitaciones automáticamente.
