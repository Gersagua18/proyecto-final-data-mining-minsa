# Maternidad adolescente en el Perú

## Problemática y decisión que orientan el trabajo

Entre 2024 y 2025, los nacimientos registrados de madres de 10 a 19 años en el Perú bajaron de 47 265 a 44 144. En ese mismo periodo aumentaron en cinco departamentos. En Ucayali pasaron de 2 605 a 2 831 y en Loreto de 4 590 a 4 659. Al revisar la programación territorial de consejería y seguimiento posparto en mayo, trasladar el descenso nacional a todos los departamentos puede llevar a anticipar cambios en la dirección equivocada. [Panel mensual del CNV por edad y domicilio](Piloto_10_19/panel_mensual_por_edad.csv)

**Problema general.** ¿Cuántos nacimientos de madres adolescentes de 10 a 19 años se esperan en cada departamento del Perú al cierre de 2026 y qué territorios prevén un aumento respecto de 2025 que amerite evaluar con mayor detalle las necesidades de atención materno-neonatal? Se conservan por separado los subgrupos de 10–14 y 15–19 años para analizarlos y mostrarlos también de forma desagregada cuando sea necesario. El trabajo se desarrolla con el CNV del MINSA; la propuesta sobre gasto neonatal quedó archivada en la rama `nacidos-presupuesto`.

## Alcance del piloto

La rama `nacidos-adolecentes` parte de `main`. El objetivo es estimar cuántos nacidos vivos de madres de **10 a 19 años cumplidos al momento del parto** se registrarán al cierre de 2026 en cada uno de los 24 departamentos del Perú y el Callao. Cada fila del CNV representa un nacido vivo. La base carece de un identificador que permita contar madres únicas.

El análisis histórico abarca los años completos de 2015 a 2025. Las series se agrupan por mes de nacimiento y departamento de domicilio materno, con un conteo total de 10–19 años y un desglose en **10–14** y **15–19**. Los 15 años pertenecen al segundo grupo. Los registros con domicilio desconocido se incluyen en el conteo nacional y se identifican por separado al comparar territorios.

En el corte local del CNV, en 2025 se contaron **44 144** nacidos vivos de madres de 10 a 19 años en el país: **1 908** de madres de 10–14 años y **42 236** de madres de 15–19 años. Esta diferencia de volumen justifica examinar la evolución de los dos grupos por separado. El piloto de esta rama se entrenó y evaluó sobre el rango completo de 10–19 años.

## Estrategia vigente y evidencia

Se selecciona un modelo por territorio entre seis configuraciones ETS, ocho SARIMA y `REF_12`, que repite los mismos meses del año anterior. Se elige el candidato de menor error absoluto acumulado en los dos ejercicios anteriores al corte; la referencia tiene prioridad en caso de empate. Para 2026, se eligió SARIMA en 11 territorios, ETS en 8 y la referencia en 6.

La validación reprodujo el corte de mayo para 25 territorios en cada año de 2021 a 2025. En esos 125 casos, el error absoluto medio fue de **98,70 nacimientos por territorio y año**, frente a **148,14** con la referencia. El error porcentual ponderado (WAPE) se calcula dividiendo la suma de errores absolutos entre los nacimientos observados **de junio a diciembre**: **8,25 %** con la estrategia elegida y **12,38 %** con la referencia. [Métricas verificadas](Piloto_10_19/metricas_ets_sarima.csv)

La proyección nacional al corte del 31 de mayo es de **44 198 nacimientos** en 2026: 18 809 observados y 25 389 previstos. Del total estimado, 44 083 corresponden a los 25 territorios y 115 a domicilio desconocido. La diferencia frente al cierre observado de 2025 es de 54 nacimientos. Para exponer el resultado, conviene hablar de un cierre previsto cercano al de 2025. En el archivo de comparación, filtrar `anio = 2026` y `estrategia = ETS_SARIMA_REF`. [Estimaciones territoriales](Piloto_10_19/comparacion_ets_sarima.csv)

**Fuente de trabajo.** El extracto del MINSA tiene corte al 31 de mayo de 2026. El CSV se almacena fuera de Git. En el espacio de trabajo compartido está en `../proyecto-final-data-mining-minsa/Datos/Originales/DATOS_ABIERTOS_CNV_31052026.CSV`. [Ficha del archivo y huella digital](Datos/Originales/README.md)

**Estado.** El [piloto CRISP-DM](Piloto_10_19/Resultados.md) está ejecutado; la [fase 1 de comprensión del negocio](Fase_01_Comprension_Negocio/Informe_Fase_01_Comprension_del_Negocio_MINSA.md) y la [fase 2 de comprensión de los datos](Fase_02_Comprension_Datos/Informe_Fase_02_Comprension_Datos_MINSA.md) ya están completas, verificadas sobre los 5 065 065 registros del CNV (`667 429` nacimientos de madres de 10 a 19 años: `26 072` de 10–14 y `641 357` de 15–19) y maquetadas con el diseño tipográfico definitivo en negro sin citas ni referencias. El siguiente entregable académico es la **fase 3 (preparación de los datos)**. El error de 2026 se verificará cuando se disponga del cierre real del CNV.

## Archivo del proyecto original

Las notas siguientes describen la entrega anterior de pronóstico de nacimientos de todas las edades maternas.

## Estado comprobado en la revisión integral del 07/12/2026

Las seis fases y la entrega están completas. El informe de revisión se encuentra en Revision_Integral_20261207/Informe_Revision_Integral_MINSA.md. Se revisaron la fuente completa, las series, los 52 artefactos guardados, las métricas y el cronograma nativo MPP/XML. Los informes se actualizaron con objetivos explícitos, diccionario de ocho entradas, distinción de orígenes de modelos y C4 cumplido en fase 6. Los programas de repetición protegen salidas existentes antes de escribir. Los contratos de fases 5 y 6 conservan el código exacto de sus ejecuciones originales en configuracion/codigo_ejecucion_20261130.txt y registran la revisión vigente por separado. La revisión conserva los modelos y sus resultados; una mejora de selección se plantea como otra iteración. Los cambios siguen locales hasta una publicación solicitada en GitHub. Esta sección prevalece sobre estados antiguos de los anexos.


## Pauta vigente de redacción — 7 de diciembre de 2026

Presentamos el proyecto como apoyo a la planificación de servicios materno-neonatales, capacidad, personal y presupuesto. Utilizamos una redacción afirmativa centrada en su aporte y conservamos las cifras, métodos, fechas y resultados comprobados. Esta pauta se aplica a informes, guías, tablero, ejecución de fases y futuras actualizaciones.


> Para continuar el proyecto, leer primero [CONTEXTO_COMPLETO_DEL_CHAT.md](CONTEXTO_COMPLETO_DEL_CHAT.md), que reúne las pautas vigentes y distingue los pendientes históricos del estado final. Las seis fases académicas y la publicación privada en GitHub ya están completas.








Revisión de fase 1: 30/11/2026, America/Lima.













## Identidad






Universidad Nacional de Moquegua, Ingeniería de Sistemas e Informática, Data Mining, ciclo VII. Docente: Wildon Rojas Paucar. Integrantes: Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.













## Decisiones acordadas






Gersael es gestor y programador; Mayerling, analista de datos. Ambos revisan selección, conclusiones y entrega. Se conserva el período 04/11/2026–04/12/2026 y el plan completo de seis fases en Microsoft Project. La revisión documental del 30/11 no declara avance ejecutado.













## Problema y alcance






Pronóstico a seis meses de conteos mensuales de nacidos vivos registrados por departamento de domicilio materno del Perú. La pregunta contrasta la precisión de ETS y SARIMA frente a referencia estacional anual sobre 2025, tras seleccionar las configuraciones con historia hasta 2024. Callao se conserva separado; los desconocidos se contabilizan aparte; nacional se evalúa separadamente. El análisis por domicilio materno aporta una referencia territorial para la planificación de servicios y recursos.













## Fase 1 revisada






El informe incluye descripción del problema en exactamente 20 líneas en el PDF, pregunta delimitada, objetivos, justificación y funcionamiento de ETS/SARIMA y punto 4 completo. El punto 4 resume las seis fases en una tabla. Se conservan los roles en 4.7, los criterios de aceptación, las tablas de actividades en 4.8 y el cierre. Se elimina Recursos y viabilidad y la página de correspondencia con Project. No se eliminó ni modificó la versión anterior.













## Fuente y antecedentes






Archivo disponible en la versión anterior: Proyecto_final_data/Documentacion/fuentes/DATOS_ABIERTOS_CNV_31052026.CSV. Corte mayo 2026. Perfil previo: 5 065 065 registros, 22 campos y 137 meses desde enero 2015. Las cifras y las 402 anomalías estructurales se verificaron mediante recorrido completo en la fase 2 del 30/11/2026. La nueva copia de la fuente está en Datos/Originales. La fase 1 no recalculó la fuente ni entrenó modelos.













## Orden metodológico






Fase 2: recopilar, describir, explorar, diagnosticar calidad y volumen inicial.






Fase 3: seleccionar, limpiar, construir, integrar y formatear; reportar tratamientos y conciliación antes/después.






Fase 4: referencia anual, ETS y SARIMA; validación 2024, decisión de configuración y parámetros.






Fase 5: prueba 2025, contraste parcial enero–mayo 2026; utilidad y límites.






Fase 6: demostración histórica junio–noviembre 2026 desde corte mayo, tablero y manual. Para un horizonte actual se requiere nueva fuente.













## Evaluación






Entrenamiento inicial 2015–2023. Dos ventanas semestrales de validación 2024, dos de prueba 2025, contraste de cinco meses 2026. No utilizar objetivos futuros al ajustar ni generar rezagos del horizonte. Candidatos elegibles si su ajuste es válido. Elegir menor WAPE que referencia, desempatar MAE y simplicidad; sin mejora o fallo, referencia. Definir configuración exacta y política de respaldo antes de la prueba.






Publicar MAE, WAPE, cobertura y amplitud de intervalos nominales del 95 %. Fuente de corte único: evaluación retrospectiva, sin evidencia de disponibilidad real de cada registro en los orígenes históricos. Registrar cualquier uso previo de la prueba.













## Cronograma






Seis fases, 30 actividades y seis hitos; 23 días laborables. EDT 1–6 como resúmenes, subactividades e hitos. Las actividades ETS y SARIMA comparten al programador al 50 % el 20 y 23/11. Las revisiones 5.2 y 5.3 comparten a la analista al 50 % el 27/11. El informe y la sustentación distribuyen 50 % de cada integrante el 04/12. Ocho horas por día es una unidad técnica, no disponibilidad real confirmada. No hay costos estimados sin datos.






El archivo Project y las tablas del informe deben mantener idénticos códigos, nombres, fechas, predecesoras, responsables y criterios.













## Archivos de trabajo






Informe en PDF, Word, MD y TXT dentro de Fase_01_Comprension_Negocio. Cronograma XML compatible con Microsoft Project y PDF en cronograma/. Los generadores y revisiones temporales están fuera de esta carpeta de entrega. No borrar todavía archivos del proyecto anterior: el usuario indicó que la limpieza se hará después.













## Formato de Project






La automatización de la instalación local de Microsoft Project falló con 0x80080005 al iniciar el servidor COM, tanto a 64 como a 32 bits. No se generó ni se afirma haber verificado un .mpp nativo. La entrega contiene el XML MSPDI completo con tareas, dependencias, calendario, recursos y asignaciones, comprobado contra el documento. Puede abrirse en Project como proyecto nuevo y guardarse allí como .mpp. No se modificó la configuración de Office ni la política de ejecución del sistema.













## Ajuste solicitado del punto 4






El usuario prefiere una tabla resumida de las seis fases, en lugar de desarrollarlas paso a paso. Se conserva 4.7, Organización y roles, y los criterios de aceptación. Se elimina Recursos y viabilidad y la página 4.8, Cronograma y correspondencia con Project. Se conservan las dos tablas bajo 4.8, Cronograma (continuación), con texto breve sobre nuestro trabajo. La redacción debe ser académica y natural, desde el equipo (primera persona plural cuando corresponda), sin narrar la gestión de archivos ni insistir en correspondencias con Project. El usuario revisará el Gantt después: no modificar todavía el XML, su PDF ni las tres hojas del anexo.













## Último ajuste del informe






Se eliminó íntegramente el apartado «4.9. Riesgos, supuestos y control de cambios». El cierre posterior se renumera como «4.9. Cierre de la fase 1 y continuidad». Se conserva el Gantt y el resto del contenido.













## Presentación de duraciones en Project






Se desactivaron Estimated en las 43 filas del XML y NewTasksEstimated. Las duraciones se muestran sin signo de interrogación; se mantienen los mismos días, fechas, dependencias y asignaciones. Project abierto requiere importar de nuevo el XML para ver este ajuste.












## Fase 2 desarrollada — 30/11/2026





Informe de 13 páginas, PDF/Word/MD/TXT, cinco gráficos y diccionario de 22 campos. Alcance: recolección, descripción y volumen, exploración y diagnóstico de calidad. Se excluyen los reportes de limpieza aplicada y de conservación antes/después: pertenecen a fase 3.











Fuente original copiada a Datos/Originales/DATOS_ABIERTOS_CNV_31052026.CSV; documentación oficial en Datos/Documentacion. SHA-256 9872da47c0b39e086176ef88cb0b283594f206033f0f8c5f1a82a72aa159705a. Se procesaron 5 065 065 filas, 22 variables y 137 meses (2015-01–2026-05); 857 244 174 bytes. 402 incidencias estructurales interpretables en ocupación. No se exportó un dataset individual limpio.











Calidad: sin vacíos físicos; -1/IGNORADO siguen siendo falta de información. 5 055 884 domicilios identificados y 9 181 desconocidos; 3 425 combinaciones observadas de territorio-mes. Pais_Madre tiene espacios laterales en 5 064 324 filas. Sin errores en las reglas numéricas y ordinales contrastadas; no se acredita validez de catálogos externos de países, distritos o IPRESS ni unicidad individual.











Métodos documentados en el informe: perfilado completo, SHA-256, cotejo semántico con diccionario oficial, EDA, variaciones porcentuales, perfil mensual normalizado, indicadores por reglas de calidad tomando ISO/IEC 25012 como referencia y alertas de Tukey (1,5 IQR). Los porcentajes de calidad no son una calificación global. IQR no es criterio de eliminación.











La exploración temporal/territorial que orienta el modelado se restringió a 2015–2023. La descripción de volumen y calidad abarca el corte completo, incluida la existencia y cantidad de registros de 2025. No se entrenaron ni seleccionaron modelos nuevos con esta fase.











Programas propios dentro de Fase_02_Comprension_Datos/programacion: analizar_datos.py y graficar_datos.py, con metadatos y requisitos. El análisis usa stdlib; los gráficos Matplotlib 3.9.2. Los generadores del documento y verificaciones de edición quedan fuera de la entrega, en aya/fase_2_20261130.











Se aprobaron 23 controles de contenido y datos. Las estadísticas y alertas de cuatro variables se contrastaron de forma independiente con NumPy, expandiendo sus frecuencias. Se verificó integridad del contenido de PDF y Word. No se modificó la fase 1 ni el Gantt.











La fase 3 se desarrolló el 30/11/2026 con selección, limpieza, construcción, integración y formato. Determinar y documentar el tratamiento de las incidencias antes de construir el panel final. Conservar los desconocidos en la contabilidad; no eliminar nacimientos por peso, talla o edad ni deduplicar por igualdad de atributos.










## Fase 3 desarrollada — 30/11/2026




Informe PDF/Word/MD/TXT de 11 páginas. Incluye las cinco tareas, métodos, fórmulas, reporte de limpieza y reporte de registros totales estables entendido como conservación de conteos, no estacionariedad.









Se seleccionaron FecNac_Año, FecNac_Mes e IdUbigeoInei; 19 columnas quedan fuera del panel sin eliminar sus nacimientos. Lectura y reconstrucción estructural de 402 líneas de ocupación; eliminación de espacios en los tres campos seleccionados afecta 0 celdas. No se afirma haber limpiado Pais_Madre ni valores clínicos no seleccionados. No hubo exclusiones, imputaciones o deduplicación.









Se conservaron los 5 065 065 registros del corte original; SHA-256 9872da47c0b39e086176ef88cb0b283594f206033f0f8c5f1a82a72aa159705a. Panel: 3 425 filas (25 ámbitos × 137 meses) y 5 055 884 registros representados. Desconocidos: 137 filas y 9 181 registros. Nacional: 137 meses y 5 065 065, sin volver a sumarlo al panel. Diferencia cero en los 137 meses.









Integración interna con catálogo de fase 2 y calendario generado, claves sin duplicados. No se incorporan población, costos o nueva información clínica. Datos largos en CSV UTF-8 con BOM, coma, identificadores como texto. Seis campos: id_serie, departamento, fecha_mes, anio, mes, nacidos_vivos. fecha_mes usa día 01 como etiqueta técnica mensual, no fecha real individual.









Los datos preparados están en Fase_03_Preparacion_Datos/datos_preparados. Cinco CSV principales: panel_departamental, serie_nacional, domicilio_desconocido, calendario_mensual y catalogo_territorial. Treinta CSV de historia/entradas/objetivos para cinco ventanas a dos niveles, más cuatro CSV de historia/entradas de la demostración. Total 39 CSV y protocolo_temporal.json; manifiesto_datos.json registra sus 40 huellas.









Ventanas: V2024_S1 (origen 2023-12, historia 108 meses), V2024_S2 (2024-06, 114), T2025_S1 (2024-12, 120), T2025_S2 (2025-06, 126), C2026_PARCIAL (2025-12, 132 y horizonte 5), DEMO2026 (2026-05, 137 y horizonte 6). Las demás tienen horizonte 6. Se conservan fecha y período de evaluación acordados; no mezclar al azar.









Programación propia: preparar_datos.py, datos_temporales.py y graficar_preparacion.py. La preparación usa stdlib. cargar_entrada(codigo,nivel) entrega historia e inputs sin objetivos. Niveles: departamental y nacional. cargar_objetivos admite validación; prueba/contraste requieren permitir_prueba=True. DEMO2026 no tiene objetivos. Los inputs incluyen calendario y rezago_12 = y(origen+h−12), siempre desde la historia disponible. El modelo no debe consultar objetivos de 2025 en fase 4.









Pasaron 35 controles. Una segunda lectura desde los campos finales del CSV, independiente de la reconstrucción de ocupación, reprodujo cada celda territorial, los desconocidos y el total nacional. Se probaron rechazo de historia futura y rezago incorrecto, conservación de tipos y separación temporal. PDF y Word se comprobaron completos.









La fuente es un corte único: evaluación retrospectiva, sin acreditar disponibilidad real de cada registro al cierre histórico. Los generadores y verificaciones documentales quedan fuera de la entrega, en aya/fase_3_20261130. No se modificaron las fases anteriores ni el Gantt.









La fase 4 se desarrolló el 30/11/2026 con selección sobre 2024 y sin evaluar objetivos de prueba. Los detalles de la ejecución y la continuación están al final de este contexto.












## Fase 4 desarrollada — 30/11/2026



Informe PDF/Word/MD/TXT de 17 páginas en Fase_04_Modelado, con cuatro figuras. Redacción desde el equipo y cinco programas propios de análisis; generadores y revisiones documentales en aya/fase_4_20261130, fuera de la entrega. Guía separada Metodologias_y_programacion_Fase_04.md/.txt y LEEME.txt con lectura y reproducción.







Se mantuvo el diseño de comparación previo y se volvió a ejecutar sobre las historias revisadas de fase 3: una referencia REF_12, seis ETS y ocho SARIMA, 26 series (25 territorios + nacional), dos ventanas semestrales de 2024. Total 780 ajustes y 390 comparaciones; cuatro ajustes no elegibles por convergencia/parámetros. No se ajustó con objetivos 2025/2026 ni se calcularon métricas de prueba. Una lista cerrada de archivos en el ejecutor bloquea paneles completos y ventanas reservadas. Registro de trece lecturas de fase 3: doce CSV de validación y protocolo temporal.







ETS: A_N_A, A_A_A, A_Ad_A, M_N_M, M_A_M, M_Ad_M. Período 12, inicialización estimada, máximo 500 iteraciones. SARIMA_01 (0,1,1)(0,1,1)12; _02 (1,1,0)(0,1,1)12; _03 (1,0,0)(1,0,0)12 con constante; _04 (1,0,1)(1,0,0)12 con constante; _05 (0,1,1)(1,0,0)12; _06 (1,1,0)(1,0,0)12; _07 (0,1,1)(0,0,1)12; _08 (1,1,1)(0,1,1)12. Los demás sin constante. L-BFGS máximo 200, restricciones AR/MA activadas. Configuraciones completas en configuracion/protocolo_modelado.json.







Cada ajuste divide por max(media de su historia,1) y devuelve pronósticos a conteos. Regla de selección: candidato completo y convergente en ambas ventanas, menor WAPE que referencia; tolerancia 1e-9 puntos, luego MAE, complejidad estructural y código. Si no mejora, referencia; si falla el reajuste o el pronóstico con intervalos, referencia. Esta política permanece en fase 5, sin nuevas búsquedas.







Selección territorial: 12 ETS, 11 SARIMA y dos referencias. Nacional: ETS_M_A_M. Cajamarca conserva REF_12 porque ningún candidato elegible mejora. Cusco tuvo ganador SARIMA_02 pero falló el reajuste hasta diciembre 2024, por lo que aplica REF_12. No se eligió otro candidato después del fallo.







Validación 2024 territorial: 300 objetivos, volumen 389 340; WAPE referencia 8,1360764 %, selección 3,9062405 %; MAE referencia 105,59, selección 50,6951897. Nacional, por separado: 12 objetivos, volumen 390 092; WAPE 5,2303046 % frente a 1,5706421 %; MAE 1700,25 frente a 510,5791058. Son métricas de selección, NO prueba 2025 ni respuesta final al problema. El WAPE conjunto suma errores y conteos, no promedia porcentajes territoriales.







Intervalos nominales 95 %: referencia normal aproximada con RMSE de diferencias anuales; ETS 2 000 simulaciones condicionales con semillas deterministas por serie/origen; SARIMA get_forecast/conf_int(.05). Límites no negativos y ampliación para contener punto. Cobertura selección 100 % territorial y nacional; referencia 97,3333 % territorial. Amplitud media selección 443,963 nacimientos territoriales y 6276,472 nacionales. No se declara calibración independiente, y no se incorpora toda la incertidumbre de selección/parámetros.







Diagnóstico previo ADF/ACF/PACF solo 2015-2023: 104 series-transformación y 2496 pares por rezago. ADF con constante, maxlag12, autolag AIC; PACF ywm. Rechazo p<.05 en 7 originales, 17 d1, 12 D1_12 y 22 combinadas, de 26. No se usa como filtro rígido ni como prueba de raíces estacionales. Ljung-Box en residuos finales hasta 2024 a 12/24 rezagos: 15 de 26 series presentan al menos una alerta p<.05. Sin ajuste de comparaciones múltiples; ETS model_df=0 aproximado; SARIMA descuenta p+q+P+Q. No afirmar ruido blanco.







Guardados 26 artefactos modelos/*.pkl.gz con historia 2015-01 a 2024-12 (120 meses), factor de escala, ajustes y configuración. configuracion/seleccion_congelada.json contiene decisiones y huellas. predicciones/reservados_2025_S1_sin_objetivos.csv contiene 156 pronósticos enero-junio 2025 sin objetivos, con intervalos y semillas. Los parámetros completos están en resultados/parametros_modelos_refit.csv; sigma2 SARIMA en escala z, se multiplica por c² para expresarla en conteos cuadrados. Nacional directo e independiente; sin reconciliación de pronósticos territoriales.







Programación en Fase_04_Modelado/programacion: modelos_pronostico.py (API), modelar.py, diagnosticar_historia.py, graficar_modelos.py y verificar_modelos.py. El ejecutor admite --fase3 y --procesos; rechaza sobrescribir un contrato existente. Leer LEEME para repetir en otra carpeta. API: ajustar(rows,config,origen), con fecha_mes e id_serie; pronosticar(bundle,horizonte=6,semilla=...,repeticiones=2000). Paquetes: Python 3.9.10, NumPy2.0.1, pandas2.2.2, SciPy1.13.1, statsmodels0.14.5, patsy1.0.1, Matplotlib3.9.2. Para abrir pickle importar modelos_pronostico desde programacion/.







Pasaron 29 controles técnicos: métricas recalculadas sin API, elegibilidad y ranking reconstruidos, 26 artefactos y 156 pronósticos/intervalos reproducidos, parámetros, Ljung-Box con fórmula independiente y rechazo de historia futura, duplicados, meses ausentes y conteos no válidos. Revisión documental: texto y tablas completos en PDF/Word, 17 páginas sin desbordes, cuatro figuras y dos logos. No se modificaron fase 1, 2, 3, fuente o Gantt.







Límite persistente: fuente de corte único, sin fechas de registro que acrediten disponibilidad histórica real. Objetivos de 2025/2026 fueron construidos/verificados en preparación y hubo modelado previo con validación2024; no es prueba ciega ni estudio preregistrado. No afirmar que estos períodos nunca se han descrito. La ejecución de fase 4 no usa sus objetivos en entrenamiento, selección o métricas.







La fase 5 se desarrolló el 30/11/2026. Evaluación 2025 y contraste parcial 2026 concluidos; decisiones y continuación se detallan al final de este contexto.









## Fase 5 desarrollada — 30/11/2026


Informe PDF/Word/MD/TXT de 16 páginas en Fase_05_Evaluacion, cuatro figuras y guía separada Metodologias_y_programacion_Fase_05.md/.txt. Incluye evaluar resultados, revisar criterios, determinar cumplimiento del negocio e identificar seis próximas iteraciones; también revisión del proceso CRISP-DM. Generadores y revisión documental en aya/fase_5_20261130, fuera de la entrega. No se modificaron las fases 1 a 4, la fuente ni el Gantt.





Se conserva selección congelada de fase 4 sin nueva búsqueda ni cambio de bandas. T2025_S1 reutiliza exactamente sus 156 pronósticos/intervalos; T2025_S2 reajusta los parámetros de la MISMA configuración con historia hasta junio 2025, 126 meses; C2026_PARCIAL hasta diciembre 2025, 132 meses, horizonte 5. Objetivos consultados explícitamente mediante permitir_prueba=True después de generar cada horizonte. Contrato de evaluación fijado antes de las métricas, con 50 insumos y sus huellas.





884 filas de predicciones: dos estrategias (selección/referencia) por 442 objetivos; 300 territorio-mes y 12 nacionales en prueba 2025; 125 territoriales y 5 nacionales en contraste parcial2026. 78 aplicaciones de la selección. Un respaldo nuevo: Ucayali, SARIMA_03 no converge en origen diciembre2025; se aplica REF_12 solo en ese contraste. Su configuración fija sigue SARIMA_03. Cajamarca y Cusco permanecen REF_12 según fase4.





Prueba2025 territorial: volumen375921; WAPE selección4,2193651762 %, referencia6,0733505178 %; MAE52,8715992134 frente76,1033333333; mejora relativa30,53 %. 17 ámbitos mejoran,6 empeoran,2 igualan. Los seis desfavorables son Arequipa,Ica,Loreto,San Martín,Tumbes,Ucayali. Cajamarca/Cusco igualan por mantener referencia. WAPE semestres selección4,6351006228 % y3,7864384515 %; referencia6,6424012348 % y5,4807687086 %. La mejora conjunta no implica éxito local para todos ni significación estadística demostrada.





Prueba2025 nacional independiente: volumen376837 (incluye916 desconocidos); WAPE1,2614170876 % frente3,5896156694 %; MAE396,1238592139 frente1127,25. Sesgo pronóstico menos real: territorial0,0859398861 %, nacional−1,1615960968 %. El sesgo neto puede compensar errores locales y no sustituye WAPE/MAE.





Los 12 territorios asignados a ETS: WAPE3,1180941830 % frente5,5846024996 % de su referencia. Los11 asignados a SARIMA:6,1342911024 % frente7,0842364428 %. Dos referencias:6,7646132256 % en ambas estrategias. Son grupos diferentes, no comparación de familias sobre las mismas series; no concluir superioridad universal de ETS. Nacional no se añade al conjunto territorial ni se fuerza reconciliación.





Intervalos2025 selección territorial:296/300,98,6666667 %, amplitud media423,7950055 nacimientos. Referencia298/300,99,3333333 %, amplitud676,1292811. Nacional12/12 para ambas; amplitud seleccion5759,3533478 vs12423,0137288. Casos fuera de banda seleccionada, todos por encima del límite superior: Áncash enero2025, Ica enero/marzo2025, Tacna enero2025. Ica10/12. No se estableció una tolerancia de cobertura o amplitud útil al inicio y no se inventa retrospectivamente; nominal95 % no garantiza calibración. Métodos de fase4 intactos.





Contraste2026enero-mayo: territorial WAPE3,4759800226 % frente4,3752542479 %, MAE44,4327574331 vs55,928. Nacional EMPEORA: WAPE1,7725334592 % frente1,0085061503 %, MAE568,0508878084 vs323,2, subestima cinco meses. No ocultar este resultado ni mezclar estos cinco pasos con el criterio de prueba2025. Ucayali aplica respaldo en este período. No hay objetivos junio2026 ni de la demostración en el corte.





Criterios originales de fase1: C1 comprensión/preparación cumplido en alcance documentado; C2 precisión cumplido porque WAPE conjunto2025 mejora; C3 incertidumbre cumplido como documentación/medición, sin acreditar calibración/uso operativo; C4 entrega pendiente de fase6. No se inventaron umbrales de mejora o cobertura. Matrices en resultados/criterios_de_exito.csv y objetivos_del_negocio.csv.





Determinación del negocio: respondida pregunta de precisión y cumplido criterio técnico en evaluación retrospectiva. Aporte a PE01/PM02: referencia predictiva disponible para apoyar el análisis y la planificación; el seguimiento propone revisar su aplicación con usuarios. Continuidad: avanzar a despliegue, con resultados, fechas y métodos identificados, sin declarar terminado todo el proyecto.





Seis iteraciones documentadas en resultados/proximas_iteraciones.csv: I1 revisar seis territorios desfavorables y nacional2026; I2 cortes fechados y demora/revisiones; I3 incertidumbre y calibración con períodos separados; I4 estabilidad de Ucayali; I5 necesidad de reconciliación y desconocidos; I6 completar entrega del proyecto y proponer revisión de utilidad con usuarios. I1–I5 son propuestas NO aplicadas. Si se aprende de2025 para mejorar, requiere nueva validación y prueba posterior; no reutilizarlo como prueba nueva.





Programación propia en Fase_05_Evaluacion/programacion: evaluar.py, revisar_criterios.py, graficar_evaluacion.py y verificar_evaluacion.py. Reutiliza API de modelos de fase4 y lector temporal de fase3; paquetes fijados en requirements. evaluar.py/verificar_evaluacion.py admiten --fase3 y --fase4. Evaluar rechaza sobrescribir contrato; repetir en otra carpeta. Resultados detallados por período, territorio, horizonte y familia fija; parámetros por origen y advertencias conservados. No se guardaron nuevos modelos para despliegue: fase6 reajustará con origen mayo2026.





Pasaron27 controles técnicos, incluidos métricas independientes, 50 insumos intactos, 156 pronósticos previos inmutables, 442 puntos/bandas reproducidos y fallo/respaldo reproducido. Se comprobaron contenido completo PDF/Word,16 páginas sin desborde y4 figuras/2 logos. Se contrastaron además familias y ejemplos numéricos del informe. Manifiestos de productos fase3/fase4 permanecen válidos.





Límites persistentes: corte único mayo2026, sin fecha de registro ni instantáneas históricas; no puede demostrarse disponibilidad real en cada origen. Objetivos ya construidos/verificados en fase3, antecedente de modelado con validación2024; no prueba ciega ni preregistro. El análisis por domicilio materno aporta una referencia territorial para la planificación. El seguimiento propuesto revisa la estabilidad y el aporte a la planificación con nuevos datos.





Próxima fase: despliegue (fase6), pendiente. Mantener configuraciones fijas y regla de respaldo; reajustar con DEMO2026, historia2015-01–2026-05 (137meses), emitir seis pasos junio–noviembre2026 SIN objetivos. La demostración conserva origen mayo2026 y horizonte junio–noviembre2026. Elaborar tablero con histórico, territorio, origen, límites y advertencias de lectura; ejemplo territorial, manual de actualización, informe y sustentación. No declarar fase6 cumplida hasta completar esos productos. No desplegar institucionalmente o publicar externamente sin instrucciones. Para pronósticos actuales se requiere corte nuevo. Mantener cronograma original04/11–04/12/2026 y roles Gersael gestor/programador, Mayerling analista.






## Revisión final de modelo y pruebas — 30/11/2026

Pedido explícito: comprobar/terminar fases4/5 y avisar ANTES de comenzar fase6. Se conserva fase6 pendiente y no se crea su carpeta.

Repetidas las29 comprobaciones de fase4 y27 de fase5 sobre copias de los entregables: todas correctas. Selección, parámetros entrenados, API científica, pronósticos y criterios permanecen intactos. No se retoca la selección con errores de prueba. Los seis ámbitos desfavorables y nacional2026 siguen documentados como límites, no como pruebas ocultadas.

Se resolvió un pendiente práctico: bibliotecas científicas antes localizadas en Proyecto_final_data. Se prepara .venv_modelo en la raíz nueva, con Python3.9 local y system-site-packages para NumPy2.0.1/pandas2.2.2, más copias locales independientes de SciPy1.13.1, statsmodels0.14.5 y patsy1.0.1. No necesita la carpeta anterior para consultar/reproducir. Es un entorno local; para otro equipo se instalan requirements en un entorno propio, no se considera portable el entorno virtual.

Nuevo acceso Fase_04_Modelado/Consultar_modelo.cmd usa ese entorno y programacion/consultar_modelo.py. Menú por código/nombre (18 o Moquegua, PE o Perú),0 sale. Carga artefacto con SHA, reproduce6 puntos/bandas enero-junio2025 con semilla, muestra modelo, explicación y métricas posteriores. --listar, --json y --solo-consulta; esta última distingue lectura guardada de reproducción. No entrena ni despliega fase6.

Nueva Guia_Modelo_Entrenado_y_Pruebas.pdf/.docx/.md/.txt de6 páginas, con definición, ejemplo Moquegua, uso, pruebas y cierre. 8 controles adicionales de consulta: reproducción26modelos, métricas disponibles, nombres/acentos/códigos, rechazo de territorio inexistente, integridad del artefacto antes de cargar, entorno sin dependencias anteriores, accesoCMD sinPYTHONPATH y menú de dos ámbitos con salida. Todos correctos. Guía PDF/Word íntegros.

Registros: Fase04/resultados/revision_cierre_modelo.json y Fase05/resultados/revision_cierre_pruebas.json. Manifiestos actualizados por adiciones/LEEME; los datos, modelos, configuración y demás resultados originales conservan huellas. LEEME raíz actualizado para orientar al modelo y las fases1–5.

Determinación: fases4y5 completas para plan del proyecto definido, modelo entrenado y evaluación reproducibles. El seguimiento revisa el error y la incertidumbre con nuevas observaciones. El criterio conjunto2025 siguecumplido (4,22 % vs6,07 %). Fase6 no iniciada: avisar al usuario antes de desarrollarla, según su instrucción actual.



## Fase 6 autorizada y desarrollada — 30/11/2026
El usuario indicó expresamente «AHORA HAS LA FASE 6», sustituyendo la condición histórica de esperar confirmación tras fases4/5. La fase6 completa la entrega: modelos, tablero, ejemplo territorial, manual e informes para apoyar la planificación.
Se reajustan las configuraciones fijas de fase4 con DEMO2026:137meses hasta mayo2026,26modelos,156pronósticos junio–noviembre2026,13ETS contando nacional/11SARIMA/2REF_12,0respaldos nuevos. No hay objetivos de ese horizonte ni métricas futuras. No se retoca la selección con 2025. Nacional independiente, con desconocidos; no reconciliación ni sumas de intervalos como banda conjunta.
Fase_06_Despliegue contiene tablero local offline, Abrir_tablero.cmd, modelos guardados, datos, contratos y resultados; informe fase6, manual e informe final enPDF/Word/MD/TXT; sustentaciónPDF/PPTX de10diapositivas y guion; metodología separada. Programas de reajuste, tablero y verificación; generadores y pruebas temporales quedan en aya/fase_6_20261130. Los resultados/verificaciones y manifiesto fijan la evidencia técnica.
C4 pasa de pendiente histórico a entrega del proyecto cumplida. C1/C2/C3 conservan su alcance; negocio: referencia predictiva disponible y revisión de aplicación con usuarios prevista. Mantener visibles 6territorios desfavorables2025 y nacionalcontraste2026(1,77%vs1,01%). Prueba retrospectiva, corte único, objetivos ya revisados; no afirmar ciego/preregistrado. Para pronóstico actual se requiere fuente nueva y versión separada. No publicar externamente ni desplegar institucionalmente sin instrucciones.
Conservar roles Gersaelgestor/programador y Mayerlinganalista, cronograma04/11–04/12/2026. Fases1–5, datos fuente y Gantt se conservan. Próximas iteraciones propuestas: deterioros locales/nacional, registro y cortes, calibración, estabilidad y utilidad. No fueron aplicadas para modificar resultados.

Verificación de cierre de fase 6: 90 controles de datos/modelos correctos, con 156 puntos e intervalos reproducidos; 11 controles de interfaz, incluidas las 78 combinaciones de 26 ámbitos y tres períodos; 25 controles documentales. Se revisaron las capturas de escritorio y móvil (390 px sin desbordamiento) y la presentación PDF. Informe de fase 6: 11 páginas; manual: 7; informe final: 9; sustentación: 10 diapositivas. PPTX comprobado como paquete XML editable y textos correspondientes; no se acredita reapertura automatizada en PowerPoint. No confundir esta limitación de revisión con una prueba de precisión del modelo.
El tablero se abre desde Abrir_proyecto.cmd en la raíz o Fase_06_Despliegue/Abrir_tablero.cmd. Los contratos y resultados están en configuracion/ y resultados/; manifiesto_despliegue.json fija las huellas de la entrega. El verificador de fase 6 fija los volúmenes de la demostración histórica y debe adaptarse deliberadamente para otro corte. La entrega local queda terminada; las propuestas de futuras iteraciones no impiden ese cierre académico ni equivalen a trabajo ya ejecutado.
