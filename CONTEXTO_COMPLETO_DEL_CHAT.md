# Historial del proyecto original de nacidos vivos

Este archivo conserva las decisiones de la versión heredada de `main`. El alcance vigente de la rama `nacidos-adolecentes` está en [CONTEXTO_PROYECTO.md](CONTEXTO_PROYECTO.md).

## Estado comprobado en la revisión integral del 07/12/2026

Las seis fases y la entrega están completas. El informe de revisión se encuentra en Revision_Integral_20261207/Informe_Revision_Integral_MINSA.md. Se revisaron la fuente completa, las series, los 52 artefactos guardados, las métricas y el cronograma nativo MPP/XML. Los informes se actualizaron con objetivos explícitos, diccionario de ocho entradas, distinción de orígenes de modelos y C4 cumplido en fase 6. Los programas de repetición protegen salidas existentes antes de escribir. Los contratos de fases 5 y 6 conservan el código exacto de sus ejecuciones originales en configuracion/codigo_ejecucion_20261130.txt y registran la revisión vigente por separado. La revisión conserva los modelos y sus resultados; una mejora de selección se plantea como otra iteración. Los cambios siguen locales hasta una publicación solicitada en GitHub. Esta sección prevalece sobre estados antiguos de los anexos.


## Pauta vigente de redacción — 7 de diciembre de 2026

Presentamos el proyecto como apoyo a la planificación de servicios materno-neonatales, capacidad, personal y presupuesto. Utilizamos una redacción afirmativa centrada en su aporte y conservamos las cifras, métodos, fechas y resultados comprobados. Esta pauta se aplica a informes, guías, tablero, ejecución de fases y futuras actualizaciones.


Documento de continuidad para los integrantes y para otro chat de Codex. Fecha de referencia del trabajo: **30 de noviembre de 2026, America/Lima**. Este archivo reúne el contexto disponible, las peticiones del usuario, sus correcciones, los acuerdos y el estado comprobado de la entrega. El nombre del archivo no implica que se haya recuperado un historial inaccesible: del chat anterior se dispone del texto pegado por el usuario, reproducido al final, y de las decisiones y evidencias conservadas en el proyecto.

## 1. Qué leer primero y cómo resolver diferencias históricas

1. Leer este documento para las pautas vigentes y la evolución de los pedidos.
2. Revisar [README.md](README.md) para abrir la aplicación y preparar el entorno.
3. Consultar el informe y los CSV/JSON de la fase afectada antes de editar cifras o conclusiones.
4. Usar [CONTEXTO_PROYECTO.md](CONTEXTO_PROYECTO.md) como registro técnico e histórico complementario. Se reproduce su contenido previo en un anexo de este documento.

Las decisiones posteriores y explícitas del usuario sustituyen los pedidos anteriores incompatibles. Un fragmento histórico o una cita no constituye un nuevo encargo. En particular: las seis fases ya están desarrolladas; el antiguo requisito de esperar antes de hacer la fase 6 quedó satisfecho y fue sustituido por «AHORA HAS LA FASE 6»; el repositorio ya fue publicado como privado. El repositorio conserva su carácter privado; una publicación pública requiere autorización del usuario.

Este contexto explica lo realizado y lo que sigue pendiente. No reemplaza los contratos, modelos, métricas o manifiestos originales; ante una discrepancia numérica se revisan los archivos de evidencia. No se inventan mensajes del chat anterior ni verificaciones que no consten.

## 2. Estado actual resumido

| Aspecto | Estado vigente |
| --- | --- |
| Tema elegido | Planificación de servicios materno-neonatales mediante pronóstico de nacidos vivos registrados. |
| Metodología | Las seis fases de CRISP-DM desarrolladas conforme al plan del proyecto. |
| Modelos | ETS, SARIMA y referencia estacional anual REF_12. |
| Unidad | Departamento-mes por domicilio materno; 24 departamentos y Callao. |
| Horizonte | Seis meses; el contraste parcial de 2026 tiene solo cinco. |
| Corte disponible | Mayo de 2026; historia desde enero de 2015. |
| Evaluación principal | Prueba 2025, después de seleccionar con validación de 2024. |
| Demostración | Junio–noviembre de 2026 desde origen mayo de 2026; sin objetivos de ese horizonte en el corte. |
| Entrega | Informes, datos agregados, modelos, programas, tablero local, manual e informe final y sustentación. |
| GitHub | [Gersagua18/proyecto-final-data-mining-minsa](https://github.com/Gersagua18/proyecto-final-data-mining-minsa), **privado**, rama `main`. |
| Colaboración | El usuario quiere compartirlo con otra persona. No se ha indicado su usuario ni se han enviado invitaciones. |
| Negocio | Pronósticos territoriales disponibles; revisión de su aplicación con usuarios prevista en el seguimiento. |

La publicación inicial en GitHub verificó 305 archivos y el commit `c369acbd5186b03b8c40755e94d7cf156507bab0`. Ese identificador corresponde a la entrega previa a este nuevo contexto. Los siguientes commits pueden añadir o corregir documentación sin que deba mantenerse ese número de archivos como una cifra inmutable.

## 3. Identidad académica y responsabilidades

- Universidad Nacional de Moquegua, Facultad de Ingenierías, Escuela Profesional de Ingeniería de Sistemas e Informática.
- Curso: Data Mining; ciclo VII; año 2026.
- Docente: Wildon Rojas Paucar.
- Integrantes: **Gersael Rojas Quijano** y **Mayerling Dayana Pancca Ccalla**.
- Confirmación expresa del usuario: **Gersael, gestor y programador; Mayerling, analista**.
- Ambos participan en revisión, conclusiones y sustentación. La tabla de responsabilidades describe la distribución del trabajo; no demuestra por sí sola revisiones humanas realizadas.

En mensajes históricos aparecen grafías abreviadas o erróneas como Gersal y nombres incompletos. Para los documentos vigentes se usan los nombres completos anteriores. No se vuelve a preguntar el reparto de roles ya confirmado. Si un nuevo encargo requiere información material que no figura aquí, se consulta al usuario; las decisiones ya confirmadas se conservan.

## 4. Origen del proyecto y elección del problema

El usuario comenzó en la carpeta `Proyecto_final_data` y proporcionó documentación, el mapa de procesos del MINSA y el dataset CNV. Solicitó identificar una problemática útil para una parte concreta del MINSA. Se consideraron perfiles asociados a bajo peso al nacer, maternidad adolescente y pronóstico de natalidad registrada para planificación. El usuario eligió explícitamente **planificación de servicios**.

Bajo peso y maternidad adolescente son antecedentes de selección del tema; no son el modelo final ni resultados principales de este proyecto. Tampoco se seleccionó un proyecto de intentos de embarazo o de aborto: el texto inicial advertía que no había intentos de concepción y que el campo de abortos/nonatos no permitía separar ambos fenómenos.

La vinculación vigente con el mapa proporcionado es:

- **PM02, Gestión para la Asignación de Recursos en Salud:** referencia de volúmenes para discutir necesidades de recursos humanos, productos, infraestructura y equipamiento.
- **PE01, Gestión Estratégica y Presupuestal:** referencia territorial y temporal para apoyar planificación y discusión presupuestal.

En el desarrollo inicial el usuario pidió enfocar la problemática en la dificultad de anticipar cuánto presupuesto y recursos asignar según necesidades. Los pronósticos aportan una base cuantitativa para analizar necesidades territoriales y orientar la planificación de servicios, capacidad, personal y presupuesto. La problemática y las conclusiones se sustentan en los datos y resultados del proyecto.

La pregunta delimitada de fase 1 es:

> ¿Qué precisión alcanzan los modelos ETS y SARIMA, frente a una referencia estacional anual, al pronosticar a seis meses los nacidos vivos registrados por departamento de domicilio materno del Perú durante 2025, tras seleccionar sus configuraciones con el historial del CNV de enero de 2015 a diciembre de 2024?

## 5. Pautas de trabajo y redacción solicitadas

### 5.1. Voz, rigor y contenido

El usuario pide informes serios, naturales y coherentes, redactados como su trabajo y el de su compañera. Se utiliza primera persona plural cuando corresponda: «analizamos», «conservamos», «comparamos». Se desarrolla cada apartado con sustancia y relación con el problema, evitando relleno, repeticiones y afirmaciones de utilidad sin prueba.

No se narra constantemente que se creó un archivo, que se correlacionó un documento o que una herramienta produjo el contenido. El usuario rechazó especialmente las referencias reiteradas al archivo de Project dentro de la exposición del proyecto. Las rutas y comandos se reservan para manuales y contexto técnico, donde sí ayudan a usar o reproducir el trabajo.

Cada fase debe considerar **todo el proyecto**, su contexto, problemática, objetivos, datos y decisiones anteriores. El usuario repitió este requisito expresamente al pedir modelado, evaluación y despliegue. No se redacta una fase como una plantilla aislada.

Si se utiliza una metodología, algoritmo, indicador, fórmula o criterio, se explica **qué se aplicó, cómo funciona y por qué se eligió**. Debe figurar en el informe y, cuando se pidió, en un TXT explicativo separado. No basta con decir que se hizo limpieza o que se verificó calidad sin documentar el procedimiento.

### 5.2. Formatos y presentación

Se trabaja con PDF para entrega, Word editable y Markdown/TXT para continuidad. El usuario autorizó mantener los MD de contexto y dijo que su posible limpieza se vería después; no ha autorizado borrar esos archivos ahora.

La referencia visual inicial fue `ESTADISTICA.docx`: carátula con los dos logotipos y datos académicos. La entrega vigente conserva carátula en Times New Roman, cuerpo Calibri de 12 puntos y tablas de aproximadamente 9,3 puntos. Los márgenes, logos y estilo se mantienen coherentes entre fases.

El pedido inicial de fase 1 fue: descripción del negocio de máximo cinco líneas; problema de veinte líneas; selección del modelo DM de máximo dos líneas; plan de aplicación en cuadro de actividades y roles. Después el usuario pidió ampliar la justificación y funcionamiento de ETS/SARIMA y rehacer partes de la fase 1. El requisito de **veinte líneas del problema** siguió vigente y se comprobó en el PDF; no se reduce a una pregunta sola. Los límites iniciales no se trasladan automáticamente a los informes completos de las demás fases.

Los veinte renglones deben desarrollar una problemática real y delimitada. La pregunta precisa variables/relación, unidad de estudio, lugar y tiempo; evita respuestas sí/no y juicios de valor. Los enlaces de investigación que aportó el usuario son apoyo de formulación, no evidencia de resultados CNV.

### 5.3. Programas y organización

Se incluye la programación que realiza análisis, preparación, modelado, evaluación y consulta. Las utilidades temporales de edición, generadores documentales, perfiles del navegador y previsualizaciones se conservan fuera de la entrega, en el área local de trabajo `aya`. No se añaden al repositorio como si fueran parte necesaria del modelo.

Una petición inicial mencionó regresión lineal/múltiple y agrupamiento como ejemplos de técnicas y sus programas. La decisión final del proyecto es **pronóstico temporal con ETS/SARIMA y referencia anual**; no se introducen regresión o clustering sin relación con la pregunta o sin un cambio de alcance solicitado.

Los documentos deben permitir entender el modelo. «Modelo terminado al 100 %» se interpretó como ajuste, programas, artefactos y pruebas completos dentro del alcance, no como exactitud predictiva del 100 %.

## 6. Carpetas, versiones y conservación

La carpeta original `Proyecto_final_data` conserva antecedentes. El usuario decidió rehacer el proyecto en una carpeta nueva, mencionada en un mensaje como «PROYECTO FINAL DATA MINNING». La carpeta real utilizada y publicada es **`PROYECTO FINAL DATA MINING`**.

La raíz local de esta entrega es `C:/Users/Lenovo/OneDrive/Documentos/Gersael/data minin/PROYECTO FINAL DATA MINING`. En otro equipo se usa la carpeta clonada, no esa ruta personal. El área `C:/Users/Lenovo/OneDrive/Escritorio/aya` contiene los preparativos y comprobaciones temporales de esta sesión; no es una dependencia del tablero o del modelo publicado.

Se conserva una carpeta por cada fase. No se eliminan la versión anterior, los originales, informes o scripts existentes por el solo hecho de parecer antiguos. El usuario dijo que se revisaría la eliminación de archivos después («pero eso aún no»). Tampoco se alteran modelos, selección, evaluaciones o Gantt para hacer que parezcan mejores.

Los hashes y manifiestos identifican las versiones. Una edición documental no justifica actualizar huellas de modelos intactos. Si se cambia un dato, código científico o modelo, hay que registrar el cambio y revisar el contrato correspondiente.

## 7. Ajustes concretos de la fase 1

El informe vigente comprende negocio, problema delimitado, elección y explicación de técnicas y plan CRISP-DM. Deben conservarse estos pedidos:

1. Problema desarrollado en veinte líneas, con sentido y sin relleno.
2. Explicar y justificar ETS y SARIMA, además de identificar CRISP-DM como metodología del proceso.
3. Tabla de responsabilidades con Gersael gestor/programador y Mayerling analista.
4. Plan completo de seis fases y cronograma original del 04/11 al 04/12 de 2026.
5. En el punto 4, una **tabla que resuma las seis fases**, en lugar de una exposición extensa de pasos para cada fase.
6. Conservar **4.7, Organización y roles**, y los criterios de aceptación.
7. Eliminar el apartado de **Recursos y viabilidad**.
8. Eliminar la página titulada «Cronograma y correspondencia con Project» y conservar **4.8, Cronograma (continuación)** con las tablas y texto breve referido al trabajo.
9. Eliminar íntegramente «4.9. Riesgos, supuestos y control de cambios». Un cierre posterior puede conservar numeración 4.9; eso no significa restaurar el apartado eliminado.
10. Mantener coherencia entre actividades, fechas, responsables, dependencias y entregables del informe y del plan de Project.

Los comentarios históricos de «todavía no modificar el Gantt» pertenecen a un momento anterior a su corrección de presentación de duraciones; no anulan la corrección que ya se realizó.

## 8. Cronograma y Microsoft Project

El usuario confirmó conservar **4 de noviembre–4 de diciembre de 2026**. El primer plan provisional de ocho semanas, 9 de noviembre–7 de enero, quedó sustituido. Se planifican seis fases, treinta actividades y seis hitos, con veintitrés días laborables y cuarenta y tres filas XML contando resúmenes y raíz.

El plan incluye calendario, recursos, dependencias y asignaciones. Las actividades ETS y SARIMA comparten programador al 50 % el 20 y 23/11; las revisiones 5.2/5.3 comparten analista al 50 % el 27/11; informe/sustentación distribuyen 50 % de cada integrante el 04/12. Las ocho horas por día son una unidad técnica, no una disponibilidad personal acreditada. No se inventan costos.

En la entrega nueva están `Fase_01_Comprension_Negocio/cronograma/Gantt_Planificacion_Servicios_MINSA.xml` y su PDF. El XML MSPDI se abre en Microsoft Project como proyecto nuevo y allí puede guardarse como `.mpp`. En esta revisión local falló la automatización COM con `0x80080005`; no se afirma que la entrega nueva incluya un `.mpp` nativo reabierto y verificado. El texto del chat anterior sí contiene una afirmación sobre un `.mpp` de aquella versión: se conserva como historia, sin transferir esa comprobación a la nueva.

El usuario mostró una captura con duraciones como «1 day?» o «3 days?». Se desactivaron `Estimated` en las 43 filas y `NewTasksEstimated`: desaparece el signo de interrogación al reimportar el XML. No se cambian los días, fechas, dependencias o responsables para solucionar esa presentación.

## 9. Separación correcta de las fases

| Fase | Tareas que corresponden | Distinción importante |
| --- | --- | --- |
| 1. Negocio | Describir problema, objetivos, criterios, técnicas, roles y plan. | Relacionar los pronósticos con la planificación de servicios y recursos. |
| 2. Comprensión de datos | Recolectar, describir, explorar y verificar calidad; diccionario, volumen y reportes descriptivos/gráficos. | Diagnostica problemas; no presenta limpieza aplicada como si ya se hubiera ejecutado. |
| 3. Preparación | Seleccionar, limpiar, construir, integrar y formatear; reporte de limpieza y conservación antes/después. | «Registros totales estables» se interpreta como conservación de conteos, no estacionariedad estadística. |
| 4. Modelado | Seleccionar técnicas, diseñar pruebas, construir y evaluar técnicamente modelos. | Selección con validación 2024; no elegir configuraciones con errores de prueba 2025. |
| 5. Evaluación | Evaluar resultados, revisar criterios, determinar cumplimiento de objetivos de negocio e identificar iteraciones. | Distingue evidencia técnica y utilidad institucional. |
| 6. Despliegue | Plan de entrega, seguimiento/mantenimiento, informe final, sustentación y revisión de experiencia. | Consulta académica local con demostración histórica; no adopción MINSA. |

La limpieza se trasladó a fase 3 por corrección expresa del usuario. No volver a mezclarla con el diagnóstico de fase 2. La programación se documenta en cada fase según lo que realmente hace, no según una lista genérica de algoritmos.


## 10. Fuente, comprensión y calidad de datos

Archivo: `Datos/Originales/DATOS_ABIERTOS_CNV_31052026.CSV`. Tamaño: **857 244 174 bytes**. SHA-256: `9872da47c0b39e086176ef88cb0b283594f206033f0f8c5f1a82a72aa159705a`. Procedencia conservada en `Datos/Documentacion/Procedencia_CNV.json`; la página oficial de referencia es [Registros de nacidos vivos en el Perú, 2026](https://www.datosabiertos.gob.pe/dataset/registros-de-nacidos-vivos-en-el-per%C3%BA-2026).

Se recorrieron **5 065 065 registros, 22 campos y 137 meses**, enero de 2015–mayo de 2026. No se descartaron registros ni se exportó una base individual limpia como producto de fase 2. Se detectaron 402 incidencias estructurales interpretables por separador no escapado en ocupación. Esas incidencias no representan 402 nacimientos eliminados.

Hay 5 055 884 domicilios identificados y 9 181 desconocidos. No hay vacíos físicos, pero códigos `-1`/`IGNORADO` siguen significando falta de información. `Pais_Madre` tiene espacios laterales en 5 064 324 filas. Las reglas numéricas/ordinales contrastadas no hallaron errores en sus dominios; eso no certifica catálogos externos de países, distritos o IPRESS ni unicidad de personas.

La fase 2 usa perfilado completo, SHA-256, cotejo con diccionario oficial, análisis exploratorio gráfico, variaciones porcentuales, perfil mensual normalizado y reglas de calidad tomando ISO/IEC 25012 como referencia. No se presenta como una certificación ISO ni se combina todo en una nota global de calidad. Tukey, con límites a 1,5 IQR, sirve como alerta exploratoria, no como razón automática de eliminación.

La exploración que orienta el modelo se restringió a 2015–2023. La descripción de volumen y calidad cubre todo el corte, incluida la existencia/cantidad de registros de 2025. No afirmar que los objetivos de prueba nunca se habían visto o descrito.

Fase 2 entregada: informe de 13 páginas en cuatro formatos, cinco gráficos y diccionario de 22 campos. Programas: `analizar_datos.py`, `graficar_datos.py`, metadatos y requisitos. El análisis usa la biblioteca estándar; los gráficos, Matplotlib 3.9.2. Se registraron 23 controles de contenido/datos y contraste independiente de estadísticas y alertas de cuatro variables mediante NumPy.

## 11. Preparación y conservación de registros

Se seleccionan `FecNac_Año`, `FecNac_Mes` e `IdUbigeoInei`; excluir 19 columnas del panel no elimina sus nacimientos. Se reconstruyen las 402 líneas estructurales de ocupación durante lectura. La eliminación de espacios en los tres campos elegidos afecta cero celdas. No se dice que se limpió `Pais_Madre` o información clínica no seleccionada.

No se excluyen, imputan o deduplican registros. No se eliminan nacimientos por peso, talla o edad ni por igualdad de atributos: registros con los mismos atributos no prueban duplicados individuales.

| Agregado | Filas | Registros representados |
| --- | --- | --- |
| Panel territorial conocido | 3 425 = 25 × 137 | 5 055 884 |
| Domicilio desconocido | 137 meses | 9 181 |
| Nacional independiente | 137 meses | 5 065 065 |

La conservación antes/después tiene diferencia cero en los 137 meses. El nacional ya contiene conocidos y desconocidos; no se suma otra vez a ambos. Integración interna con catálogo territorial y calendario, sin incorporar costos, población ni variables clínicas nuevas. Claves sin duplicados.

Formato largo: CSV UTF-8 con BOM, separador coma, identificadores de texto. Campos del panel: `id_serie`, `departamento`, `fecha_mes`, `anio`, `mes`, `nacidos_vivos`. El día 01 es una etiqueta mensual técnica, no una fecha de nacimiento individual. Callao permanece como ámbito propio; los códigos territoriales conservan ceros iniciales y el nacional usa `PE`.

Los datos están en `Fase_03_Preparacion_Datos/datos_preparados/`: cinco CSV principales (panel, nacional, desconocidos, calendario y catálogo), ventanas temporales y protocolo. En total 39 CSV y `protocolo_temporal.json`; `manifiesto_datos.json` registra 40 huellas. Fase 3 entregada: informe de 11 páginas, 35 controles y segunda lectura independiente que reprodujo cada celda, desconocidos y total nacional.

## 12. Diseño temporal y protección de objetivos

| Ventana | Origen | Meses de historia | Horizonte | Función |
| --- | --- | --- | --- | --- |
| V2024_S1 | 2023-12 | 108 | 6 | Selección, primer semestre 2024. |
| V2024_S2 | 2024-06 | 114 | 6 | Selección, segundo semestre 2024. |
| T2025_S1 | 2024-12 | 120 | 6 | Prueba, primer semestre 2025. |
| T2025_S2 | 2025-06 | 126 | 6 | Prueba, segundo semestre 2025. |
| C2026_PARCIAL | 2025-12 | 132 | 5 | Contraste enero–mayo 2026. |
| DEMO2026 | 2026-05 | 137 | 6 | Demostración junio–noviembre sin objetivos. |

No se mezcla al azar el orden temporal. En cada origen se usan únicamente su historia y entradas disponibles. La API de fase 3 `cargar_entrada(codigo,nivel,base=...)` entrega historia/entradas sin objetivos; `cargar_objetivos` permite validación, exige `permitir_prueba=True` para prueba/contraste y rechaza objetivos de demostración. Niveles: `departamental` y `nacional`.

El rezago anual de las entradas es `y(origen + h − 12)` y pertenece a la historia. No se construyen rezagos consultando valores futuros. La fase 4 bloqueó el acceso a paneles completos y ventanas reservadas mediante lista cerrada de archivos. La evaluación de fase 5 consulta los objetivos después de generar el pronóstico del origen.

La separación de ejecución no convierte la evaluación en ciega: existe un corte único, objetivos previamente preparados/revisados y antecedente de modelado. Debe mantenerse esa limitación, incluso al explicar controles contra filtración temporal.

## 13. Técnicas, selección y artefactos del modelo

### 13.1. Candidatos y ajuste

Se compararon 15 candidatos por serie: REF_12, seis ETS y ocho SARIMA, en 26 series y dos orígenes de validación. Total: **780 ajustes y 390 comparaciones**; cuatro ajustes no elegibles por convergencia/parámetros.

ETS: `ETS_A_N_A`, `ETS_A_A_A`, `ETS_A_Ad_A`, `ETS_M_N_M`, `ETS_M_A_M`, `ETS_M_Ad_M`. Representan distintas componentes de error, tendencia y estacionalidad; `N` indica ausencia de tendencia y `Ad` tendencia aditiva amortiguada. Período anual 12, inicialización estimada y máximo 500 iteraciones.

| Código | Orden ordinario | Orden estacional, período 12 | Constante |
| --- | --- | --- | --- |
| SARIMA_01 | (0,1,1) | (0,1,1) | No |
| SARIMA_02 | (1,1,0) | (0,1,1) | No |
| SARIMA_03 | (1,0,0) | (1,0,0) | Sí |
| SARIMA_04 | (1,0,1) | (1,0,0) | Sí |
| SARIMA_05 | (0,1,1) | (1,0,0) | No |
| SARIMA_06 | (1,1,0) | (1,0,0) | No |
| SARIMA_07 | (0,1,1) | (0,0,1) | No |
| SARIMA_08 | (1,1,1) | (0,1,1) | No |

SARIMA utiliza L-BFGS, máximo 200 iteraciones, restricciones AR/MA activadas. Cada ajuste escala por `max(media de su historia, 1)` y devuelve los pronósticos a conteos. El protocolo completo está en `Fase_04_Modelado/configuracion/protocolo_modelado.json`.

### 13.2. Regla fija de selección y respaldo

Un candidato debe ser válido, completo y convergente en ambas ventanas de 2024 y mejorar el WAPE de REF_12. Se usa tolerancia de 1e-9 puntos porcentuales; luego se desempata por MAE, complejidad estructural y código. Si nadie mejora, se mantiene REF_12. Si falla el reajuste o el pronóstico con intervalos, se usa REF_12 y se registra la causa, sin elegir después otro candidato que parezca conveniente.

La selección territorial fija conserva **12 ETS, 11 SARIMA y dos referencias**; el nacional utiliza `ETS_M_A_M`. Cajamarca mantiene REF_12 por no haber mejora elegible. En Cusco ganó SARIMA_02, pero falló el reajuste hasta diciembre de 2024: se conserva REF_12. No confundir «candidato ganador de validación» y «candidato finalmente aplicado».

No se vuelve a buscar configuraciones con los resultados de 2025. Se pueden reestimar parámetros de la misma configuración al avanzar el origen; eso es diferente de volver a seleccionar un modelo.

### 13.3. Incertidumbre y diagnósticos

Intervalos nominales de 95 %: referencia con aproximación normal y RMSE de diferencias anuales; ETS con 2 000 simulaciones condicionales y semilla registrada; SARIMA con `get_forecast`/`conf_int(.05)`. Se restringen límites a conteos no negativos y se amplían cuando hace falta para contener al punto. No se atribuye a estos intervalos toda la incertidumbre de selección, parámetros o cambios de registro.

No sumar límites mensuales y llamarlos intervalo conjunto del semestre: haría falta considerar dependencia entre errores. La suma de puntos es una expectativa agregada, no una nueva banda de incertidumbre.

Diagnósticos previos ADF/ACF/PACF solo con 2015–2023. ADF con constante, `maxlag=12`, `autolag=AIC`; PACF `ywm`. No se usa ADF como filtro rígido ni como prueba específica de raíces estacionales. En los residuos finales hasta 2024, Ljung–Box a 12/24 rezagos tiene al menos una alerta p<0,05 en 15 de 26 series; no se afirma ruido blanco. No se ajustaron comparaciones múltiples y los grados de libertad ETS son aproximados.

### 13.4. Modelos guardados y consulta

Los 26 artefactos `Fase_04_Modelado/modelos/*.pkl.gz` corresponden a enero de 2015–diciembre de 2024, **120 meses**. `seleccion_congelada.json` guarda decisiones y huellas. Los 156 pronósticos reservados de enero–junio 2025 se generaron inicialmente sin objetivos. Los parámetros están en `resultados/parametros_modelos_refit.csv`; la varianza SARIMA en escala z requiere multiplicar por el cuadrado del factor para expresarla en conteos cuadrados.

API: `ajustar(rows, config, origen)` y `pronosticar(bundle, horizonte=6, semilla=..., repeticiones=2000)`. Para cargar los artefactos debe poder importarse `modelos_pronostico` desde `programacion/`. Las huellas se revisan antes de cargar los modelos de esta entrega.

`Fase_04_Modelado/Consultar_modelo.cmd` usa el entorno local y admite menú/códigos/nombres; 18 es Moquegua, PE es Perú y 0 sale del menú. `--listar`, `--json`, `--solo-consulta` permiten otras consultas; esta última lee resultados sin reproducir el modelo. La guía de seis páginas `Guia_Modelo_Entrenado_y_Pruebas` explica su uso. Esta consulta de fase 4 no debe confundirse con el tablero y los modelos reajustados de fase 6.

## 14. Resultados de validación, prueba y contraste

### 14.1. Indicadores utilizados

- Error: `e = pronóstico − real`.
- MAE: `sum(|e|) / n`, en nacimientos.
- WAPE: `100 × sum(|e|) / sum(real)`, con volumen real positivo. El WAPE conjunto se calcula sumando errores y observados, no promediando porcentajes de los territorios.
- Sesgo porcentual: `100 × sum(e) / sum(real)`; puede compensar errores positivos/negativos y no sustituye MAE/WAPE.
- Cobertura: porcentaje de observados dentro de su intervalo.
- Amplitud media: promedio de `límite superior − límite inferior`.

La serie nacional se evalúa por separado; no se agrega a los 25 territorios para inflar el número de objetivos. No se inventan umbrales de éxito, error o cobertura que no se acordaron al inicio.

### 14.2. Validación de selección, 2024

| Nivel | WAPE selección | WAPE referencia | MAE selección | MAE referencia |
| --- | --- | --- | --- | --- |
| Territorial | 3,9062405 % | 8,1360764 % | 50,6951897 | 105,59 |
| Nacional | 1,5706421 % | 5,2303046 % | 510,5791058 | 1 700,25 |

Son resultados usados para seleccionar, no la respuesta final de prueba. Volúmenes: 389 340 territoriales conocidos y 390 092 nacionales. Cobertura seleccionada 100 % en ambos niveles, sin acreditar calibración independiente.

### 14.3. Prueba 2025

| Nivel | WAPE selección | WAPE referencia | MAE selección | MAE referencia |
| --- | --- | --- | --- | --- |
| Territorial, 300 objetivos | 4,2193651762 % | 6,0733505178 % | 52,8715992134 | 76,1033333333 |
| Nacional, 12 objetivos | 1,2614170876 % | 3,5896156694 % | 396,1238592139 | 1 127,25 |

Mejora relativa territorial del WAPE: 30,53 %. Volumen conocido: 375 921; nacional: 376 837, incluidos 916 domicilios desconocidos. WAPE de selección por semestre: 4,6351006228 % y 3,7864384515 %; referencia: 6,6424012348 % y 5,4807687086 %.

Mejoran **17** ámbitos, empeoran **6** y **2** igualan. Desfavorables: Arequipa, Ica, Loreto, San Martín, Tumbes y Ucayali. Cajamarca y Cusco igualan por conservar referencia. La mejora conjunta no significa mejora universal ni significación estadística demostrada.

Cobertura seleccionada territorial: **296/300 = 98,6666667 %**; amplitud media 423,7950055 nacimientos. Referencia: 298/300 = 99,3333333 %, amplitud 676,1292811. Nacional: 12/12 para ambas, con amplitudes 5 759,3533478 y 12 423,0137288. Fuera de banda seleccionada, siempre por encima del límite superior: Áncash enero 2025, Ica enero/marzo y Tacna enero; Ica tiene 10/12 dentro.

Los territorios asignados a ETS y SARIMA son grupos distintos. Sus métricas de grupo no permiten concluir que una familia es universalmente superior sobre las mismas series.

### 14.4. Contraste enero–mayo de 2026

| Nivel | WAPE selección | WAPE referencia | MAE selección | MAE referencia |
| --- | --- | --- | --- | --- |
| Territorial, 125 objetivos | 3,4759800226 % | 4,3752542479 % | 44,4327574331 | 55,928 |
| Nacional, 5 objetivos | 1,7725334592 % | 1,0085061503 % | 568,0508878084 | 323,2 |

El nacional **empeora y subestima los cinco meses**. Ese resultado debe permanecer visible y no mezclarse con el criterio principal de prueba 2025. Ucayali utiliza REF_12 en este origen porque SARIMA_03 no converge; su configuración fija sigue siendo SARIMA_03.

La evaluación de fase 5 conserva 884 filas: dos estrategias por 442 objetivos (312 de prueba 2025 y 130 de contraste 2026), en dos niveles. Se registran 78 aplicaciones de la selección y un respaldo nuevo en el contraste. No se cambian selección ni bandas para mejorar los errores ya conocidos.

## 15. Demostración, tablero y cierre de fase 6

Antes de autorizar la fase 6, el usuario exigió comprobar que el modelo de fase 4 y las pruebas de fase 5 estuvieran completos y entendibles, y avisarle. Esa revisión se realizó: se repitieron los 29 controles de fase 4 y los 27 de fase 5 y se añadieron ocho comprobaciones de consulta. Se resolvió la dependencia local de bibliotecas antes ubicadas en el proyecto anterior. Posteriormente el usuario autorizó expresamente desarrollar fase 6.

La demostración reajusta las configuraciones fijas hasta mayo de 2026, **137 meses**, y guarda **26 modelos y 156 pronósticos** para junio–noviembre. Son 13 ETS contando nacional, 11 SARIMA y dos REF_12. No hubo respaldos nuevos por fallo en este reajuste; se conservan las dos referencias ya fijadas. Ucayali pudo volver a aplicar SARIMA_03 en la demostración.

El contrato fija ocho insumos, hash del programa/selección y huellas de los modelos. El reajuste no consulta objetivos de prueba o futuro. Se guardan puntos, intervalos, referencia, parámetros y registro de ajustes. No se calculan errores de junio–noviembre sin observados. Se trata de una demostración histórica al 30/11/2026 y no de un pronóstico actual de diciembre en adelante.

El tablero se abre con `Abrir_proyecto.cmd`, `Fase_06_Despliegue/Abrir_tablero.cmd` o `Fase_06_Despliegue/tablero/index.html`. Funciona sin servidor ni Internet, con datos agregados. Permite 26 ámbitos, tres períodos, contexto reciente/completo, referencia opcional, gráfico, tabla, CSV, impresión, evaluación y límites. La prueba de 2025 y el contraste de 2026 se presentan separados de la demostración. «Sin observación» no significa cero.

Moquegua es el ejemplo de uso: SARIMA_02; suma puntual semestral 823,3432138, promedio 137,2238690 y referencia total 854. No se calcula una banda conjunta sumando límites. La serie nacional se muestra aparte, sin reconciliación de pronósticos.

Entregables principales de fase 6:

- Informe de despliegue, 11 páginas: `Informe_Fase_06_Despliegue_MINSA` en PDF, Word, MD y TXT.
- Manual de uso y actualización, 7 páginas: `Manual_Uso_y_Actualizacion_MINSA`, en los cuatro formatos.
- Informe final de las seis fases, 9 páginas: `Informe_Final_Proyecto_MINSA`, en los cuatro formatos.
- `Sustentacion_Proyecto_MINSA.pdf` y `.pptx`, diez diapositivas; `Guion_Sustentacion.md/.txt`.
- Metodologías y programación explicadas aparte en MD/TXT.
- Datos, 26 artefactos, contratos, gráficos, programa de reajuste, constructor de tablero y verificador.

Pasaron **90 controles de datos/modelos, 11 de interfaz y 25 documentales: 126 en esta entrega**. La interfaz cubrió 78 combinaciones de ámbito/período, CSV, advertencias, teclado, impresión y móvil. Los 156 puntos e intervalos se reprodujeron desde los modelos. Los PDF/Word conservaron texto y tablas, dos logos en portada y páginas sin desbordes. El PPTX se comprobó como paquete XML editable y en correspondencia de textos; no se afirma reapertura automatizada en PowerPoint. Estas 126 comprobaciones no son una precisión del modelo del 126 % ni se suman arbitrariamente a controles de otras fases.

El navegador local de pruebas requirió permisos del entorno para control y descarga; se corrigió el rango reciente del gráfico y un desbordamiento móvil. La captura final a 390 px quedó con escala 1 y sin desbordamiento de página. Las utilidades de esa comprobación están fuera del repositorio, no son requisitos para usar el tablero.

## 16. Criterios del proyecto, límites y próximas iteraciones

| Criterio | Determinación vigente |
| --- | --- |
| C1, comprensión/preparación | Cumplido en el alcance documentado, con calidad, panel y trazabilidad. |
| C2, precisión | Cumplido para WAPE territorial conjunto de prueba 2025 frente a referencia. |
| C3, incertidumbre | Estimada, documentada y medida; el seguimiento revisa cobertura y amplitud con nuevos observados. |
| C4, entrega | **Cumplido conforme al plan del proyecto** con fase 6; «pendiente» en textos anteriores es histórico. |
| Objetivo amplio de negocio | Referencia predictiva disponible; revisión de aplicación con usuarios prevista. |

Límites que no deben desaparecer al reescribir informes o explicar el proyecto:

1. Corte único, sin fechas de inscripción ni instantáneas históricas: disponibilidad real en orígenes pasados no demostrada.
2. Objetivos previamente preparados/revisados y antecedente de modelado: no estudio ciego ni preregistrado.
3. Conteos por domicilio materno como referencia territorial y mensual para la planificación.
4. Nacional independiente con desconocidos; sin reconciliación forzada ni doble conteo.
5. Mejora agregada coexistiendo con seis territorios desfavorables y contraste nacional desfavorable.
6. Intervalos nominales, con amplitudes relevantes y sin garantía de calibración futura.
7. Sin entrevistas, validación institucional, ahorros, cambios de atención o aprobación humana inventados.
8. Sin objetivos de la demostración en la fuente: no inventar ceros o exactitud para meses no observados.

Próximas iteraciones propuestas, no ejecutadas para retocar los resultados:

- I1: revisar los seis territorios desfavorables y el nacional 2026.
- I2: disponer de cortes fechados y estudiar demora/revisiones del registro.
- I3: estudiar incertidumbre/calibración con períodos separados.
- I4: revisar estabilidad de ajustes en Ucayali.
- I5: acordar necesidad de reconciliación y tratamiento de desconocidos.
- I6: completar entrega del proyecto y proponer revisión de utilidad con usuarios; la entrega ya se completó, la revisión con usuarios sigue pendiente.

Si se aprende de 2025 para cambiar la selección, hace falta una nueva validación y una prueba posterior. No se puede reutilizar 2025 como una prueba nueva e independiente de esa decisión. Las iteraciones abiertas no impiden cerrar la entrega del proyecto ya solicitada.


## 17. Entorno, programas y reproducción para otra persona

El entorno original usa Python 3.9.10, NumPy 2.0.1, pandas 2.2.2, SciPy 1.13.1, statsmodels 0.14.5, patsy 1.0.1 y Matplotlib 3.9.2. El archivo de dependencias publicado está en **`requirements.txt` en la raíz**, con copia científica en `Fase_04_Modelado/programacion/requirements.txt`. Algunas referencias narrativas anteriores mencionan un nombre `requirements_modelado.txt`; para los comandos hay que usar los archivos realmente existentes anteriores.

La carpeta `.venv_modelo` de esta computadora utiliza paquetes locales y algunos del intérprete base. No se considera portable y quedó excluida de Git. Para otro equipo se crea un entorno propio con las versiones fijadas; no depende de `Proyecto_final_data` ni del área `aya` para ejecutar la consulta publicada.

Para consultar el tablero basta descargar/clonar el repositorio y abrir `Fase_06_Despliegue/tablero/index.html` con todos sus archivos acompañantes. GitHub muestra el código del HTML al abrirlo en la vista del repositorio: no es un sitio web publicado ni una aplicación servida por GitHub Pages.

Desde PowerShell en la raíz y con el intérprete de la versión del proyecto:

```powershell
python -m venv .venv_modelo
./.venv_modelo/Scripts/python.exe -m pip install -r requirements.txt
./.venv_modelo/Scripts/python.exe -B Fase_06_Despliegue/programacion/verificar_despliegue.py
```

La comprobación reproduce los modelos guardados y no necesita el CSV individual original. Para repetir todo el reajuste, conservando la demostración entregada:

```powershell
./.venv_modelo/Scripts/python.exe -B Fase_06_Despliegue/programacion/generar_demostracion.py --proyecto . --ventana DEMO2026 --salida ./Repeticiones/DEMO2026_revision
./.venv_modelo/Scripts/python.exe -B Fase_06_Despliegue/programacion/generar_tablero.py --proyecto . --fase6 ./Repeticiones/DEMO2026_revision
```

El generador rechaza una salida con contrato ya existente. Para los enlaces documentales de esa repetición se copian también los informes de fase 6. `Repeticiones/` queda fuera del historial Git por defecto.

Para una fuente nueva se repiten las verificaciones de fases 2/3 y se crea otra ventana de uso `demostracion`, origen igual al nuevo corte, seis pasos y sin objetivos del horizonte. Se reestiman parámetros sin volver a seleccionar con 2025. La nueva versión exige revisar valores esperados de los verificadores, conteos y rótulos; algunos nombres y fechas lógicas del programa están fijados a esta entrega histórica. No se promete que pasar otra fecha a un script sustituya esa revisión. Se conservan fuente y versión anteriores.

Programas principales por fase:

| Fase | Programas |
| --- | --- |
| 2 | `analizar_datos.py`, `graficar_datos.py`, metadatos y requisitos. |
| 3 | `preparar_datos.py`, `datos_temporales.py`, `graficar_preparacion.py`. |
| 4 | `modelos_pronostico.py`, `modelar.py`, `diagnosticar_historia.py`, `graficar_modelos.py`, `verificar_modelos.py`, `consultar_modelo.py`. |
| 5 | `evaluar.py`, `revisar_criterios.py`, `graficar_evaluacion.py`, `verificar_evaluacion.py`. |
| 6 | `generar_demostracion.py`, `generar_tablero.py`, `verificar_despliegue.py`; aplicación HTML/CSS/JS. |

### Guía didáctica de fase 4 — 01/12/2026

El usuario pidió una carpeta `explicacion` dentro de fase 4, con MD o TXT que explique qué es la fase, qué es y hace el modelo, cómo funciona y cómo correrlo. Se agregó [Fase_04_Modelado/explicacion/README.md](Fase_04_Modelado/explicacion/README.md) y la misma explicación en `EXPLICACION_FASE_4.txt`. Incluye inicio por `Consultar_modelo.cmd`, interpretación de ETS/SARIMA/REF_12, ejemplo Moquegua, instalación en otro equipo, consulta guardada frente a reproducción, repetición del entrenamiento en carpeta nueva y diferencia con el tablero de fase 6. Es documentación complementaria; se conservan los modelos, configuración, parámetros y resultados del experimento.

## 18. GitHub, autorización y colaboración

El usuario pidió poner el proyecto en GitHub y confirmó el nombre **`proyecto-final-data-mining-minsa`** y visibilidad **privada**, porque lo compartirá con otra persona. La cuenta autenticada y propietaria es **Gersagua18**; remoto `https://github.com/Gersagua18/proyecto-final-data-mining-minsa.git`, rama `main`.

La sesión no llegó a disponer de herramientas activas del plugin GitHub. Se utilizó la alternativa local disponible: Git 2.56.1.windows.1, Git Credential Manager y la API oficial de GitHub. El usuario autorizó el acceso por dispositivo. No se incluyen aquí tokens, contraseñas, códigos temporales de vinculación ni material de autenticación.

La publicación inicial creó el repositorio privado, configuró el remoto, generó el commit inicial y comprobó mediante GitHub que el SHA de `main` y el árbol de archivos coincidían con el índice local. Se verificaron 305 archivos, 55 787 842 bytes de contenido versionado, preservando los 300 archivos originales y agregando cinco archivos de preparación: README, reglas Git y dependencias/documentación de fuente.

Reglas de empaquetado vigentes:

- Se incluyen informes de las seis fases, programas, datos agregados, modelos y aplicación.
- El CSV individual original, de 857 244 174 bytes, permanece local y se excluye del historial Git. GitHub bloquea archivos mayores de 100 MiB en Git normal; no se configuró Git LFS ni se subió una release con ese CSV.
- [Datos/Originales/README.md](Datos/Originales/README.md) y [Datos/Documentacion/Procedencia_CNV.json](Datos/Documentacion/Procedencia_CNV.json) conservan procedencia, nombre, tamaño y hash. Si la fuente oficial reemplazó ese corte, se solicita la copia original al responsable.
- El entorno virtual, cachés, credenciales locales y repeticiones temporales quedan excluidos por `.gitignore`. Ningún original se borra por quedar excluido de Git.
- `.gitattributes` contiene `* -text` para evitar cambios automáticos de fin de línea que invaliden SHA-256. Los PDF/Word/PPTX/imágenes/modelos se tratan como binarios.
- No se ha elegido ni añadido una licencia nueva que altere la titularidad de datos o documentos de terceros.

El usuario dijo que lo compartirá con otra persona, pero no indicó un nombre de usuario ni ordenó enviar una invitación concreta. A la fecha de esta entrega no se enviaron invitaciones. El propietario puede usar **Settings → Collaborators → Add people**; la persona invitada necesita cuenta y debe aceptar. Mantenerlo privado: compartir el enlace por sí solo no concede acceso.

No se cambia visibilidad, se publica un sitio, se invita a terceros, se borra historial o se fuerza un push por deducción a partir de la petición de añadir contexto. Las siguientes ediciones se realizan con commits normales y comprobación del remoto.

## 19. Índice de evidencias y documentos que consultar

- Fuente/documentación: `Datos/Originales/README.md` y `Datos/Documentacion/`.
- Preparación: `Fase_03_Preparacion_Datos/datos_preparados/`, protocolo temporal y manifiesto de datos.
- Configuración fija: `Fase_04_Modelado/configuracion/seleccion_congelada.json` y `protocolo_modelado.json`.
- Modelado: artefactos en `Fase_04_Modelado/modelos/`, parámetros, predicciones reservadas y `manifiesto_modelado.json`.
- Evaluación: `Fase_05_Evaluacion/predicciones/evaluacion_2025_y_contraste_2026.csv`, métricas y criterios en `resultados/`, `manifiesto_evaluacion.json`.
- Demostración: `Fase_06_Despliegue/datos/`, `modelos/`, `configuracion/` y `manifiesto_despliegue.json`.
- Cierre: `Fase_06_Despliegue/resultados/resumen_cierre_fase_6.json`, `verificacion_despliegue.json`, `verificacion_navegador.json` y `verificacion_documental.json`.
- Informes PDF/Word/MD/TXT en las carpetas respectivas. El siguiente inventario identifica los PDF principales presentes al preparar este contexto.

- [Informe_Fase_01_Comprension_del_Negocio_MINSA.pdf](Fase_01_Comprension_Negocio/Informe_Fase_01_Comprension_del_Negocio_MINSA.pdf)
- [Informe_Fase_02_Comprension_Datos_MINSA.pdf](Fase_02_Comprension_Datos/Informe_Fase_02_Comprension_Datos_MINSA.pdf)
- [Informe_Fase_03_Preparacion_Datos_MINSA.pdf](Fase_03_Preparacion_Datos/Informe_Fase_03_Preparacion_Datos_MINSA.pdf)
- [Guia_Modelo_Entrenado_y_Pruebas.pdf](Fase_04_Modelado/Guia_Modelo_Entrenado_y_Pruebas.pdf)
- [Informe_Fase_04_Modelado_MINSA.pdf](Fase_04_Modelado/Informe_Fase_04_Modelado_MINSA.pdf)
- [Informe_Fase_05_Evaluacion_MINSA.pdf](Fase_05_Evaluacion/Informe_Fase_05_Evaluacion_MINSA.pdf)
- [Informe_Fase_06_Despliegue_MINSA.pdf](Fase_06_Despliegue/Informe_Fase_06_Despliegue_MINSA.pdf)
- [Informe_Final_Proyecto_MINSA.pdf](Fase_06_Despliegue/Informe_Final_Proyecto_MINSA.pdf)
- [Manual_Uso_y_Actualizacion_MINSA.pdf](Fase_06_Despliegue/Manual_Uso_y_Actualizacion_MINSA.pdf)
- [Sustentacion_Proyecto_MINSA.pdf](Fase_06_Despliegue/Sustentacion_Proyecto_MINSA.pdf)

## 20. Guía de continuidad y pendientes reales

Al abrir este repositorio en otro chat:

1. Confirmar que se está trabajando sobre esta versión, sin mezclarla con `Proyecto_final_data`.
2. Leer las pautas vigentes y el historial antes de volver a preguntar roles, fechas, modelos o visibilidad ya confirmados.
3. Considerar las seis fases académicas completas; no rehacerlas ni empezar una séptima fase por una frase histórica pendiente.
4. Identificar el cambio que el usuario pide ahora y revisar solo los archivos necesarios, conservando los resultados anteriores.
5. Cuando se modifique un documento, mantener el tono, la carátula y los formatos acordados; comprobar que el texto, tablas y cifras no se pierdan entre formatos.
6. Para cambios científicos, comprobar datos, ventanas, contrato y selección antes de entrenar. No modificar resultados para ocultar deterioros.
7. Para actualizar el horizonte, pedir/obtener una fuente nueva; no inventar observados de junio–noviembre ni presentar esta demo como actual.
8. Para colaborar, mantener privado y gestionar acceso solo cuando haya una instrucción y un destinatario concretos.
9. Conservar contexto y anotaciones de decisiones: el usuario solicitó expresamente que todo ese contexto esté disponible en un MD del repositorio.

Pendientes no resueltos por esta entrega: validación institucional, métricas de utilidad real, nuevos cortes con fechas de registro, calibración independiente, revisión de deterioros locales/nacional, estabilidad y posible reconciliación. También sigue sin definirse la identidad de la persona a invitar. La limpieza futura de archivos antiguos no está autorizada todavía.

## 21. Relación cronológica de solicitudes del usuario

La relación siguiente normaliza ortografía y agrupa mensajes cuando su sentido es el mismo; no se presenta como exportación literal completa. El texto pegado del chat más antiguo sí se conserva por separado en el anexo A.

1. Preguntar si se podían crear archivos para Microsoft Project.
2. Analizar el dataset y el mapa de procesos del MINSA en `Proyecto_final_data` para proponer un problema de minería de datos.
3. Explicar problemáticas alternativas, el papel del MINSA y a qué procesos ayudarían.
4. Elegir planificación de servicios y pedir Gantt con CRISP-DM, tareas y dos integrantes.
5. Corregir el cronograma a 4 de noviembre–4 de diciembre.
6. Pedir informe con negocio de cinco líneas, problema de veinte, selección de modelo DM de dos y plan en cuadro de actividades/roles.
7. Pedir seguir tipografía, carátula y estilo de un documento de referencia y mejorar redacción académica.
8. Reorientar el problema hacia anticipar recursos/presupuesto según necesidades; evitar veinte líneas centradas solo en describir datos.
9. Incorporar el Gantt al informe y correlacionarlo con el punto 4; continuar hasta completar el anexo.
10. Preguntar si ese trabajo era fase 1 y qué faltaba de las seis fases.
11. Crear una carpeta por fase y dejar cierre/decisiones en TXT y MD para futuros contextos.
12. Identificar el PDF con nombre numérico de fase 1 como informe de referencia para el resto del desarrollo.
13. Explicar qué se hace en fase 2 y desarrollarla; luego desarrollar fase 3.
14. Preguntar cómo compartir el chat con otra persona para que lo abra en Codex.
15. Solicitar diccionario, descripción, exploración gráfica, calidad, volumen, limpieza y registros totales estables; programas adecuados al tipo de modelo y explicación de cada metodología en PDF y TXT.
16. Revisar si fase 3 necesitaba mejoras y advertir que limpieza y otras tareas se habían mezclado con fase 2.
17. Confirmar que selección, limpieza, construcción, integración y formato corresponden a fase 3; rearmar fases 2/3 con orden antes de seguir.
18. Desarrollar fase 4 en su carpeta, respetando ese orden.
19. Rehacer el proyecto en la carpeta nueva como un trabajo serio y natural; dejar para más adelante la eliminación de archivos o scripts prescindibles.
20. Rehacer fase 1: formulación clara y delimitada del problema en veinte líneas sin relleno; justificar y explicar ETS/SARIMA; agregar roles; rehacer punto 4; continuar usando MD para contexto; proporcionar plan completo compatible con Project.
21. Confirmar expresamente roles: Gersael gestor/programador; Mayerling analista.
22. Confirmar conservar fechas originales y que Project represente las seis fases completas, con responsables, fechas y entregables del plan.
23. Simplificar punto 4 a tabla de seis fases; conservar 4.7; eliminar recursos/viabilidad y referencias reiteradas al archivo; conservar 4.8 como Cronograma (continuación).
24. Quitar todo el apartado 4.9 de riesgos/supuestos/control de cambios.
25. Preguntar por qué no se generaba el Gantt nativo de Project y mostrar una captura con días de duración que parecían raros.
26. Pedir nueva fase 2 con recolección, descripción, exploración y verificación de calidad; incluir solo los reportes que realmente pertenecen a esa fase y explicar métodos/fórmulas.
27. Pedir fase 3 completa con sus cinco tareas y con la misma forma de trabajo y voz de autor.
28. Pedir fase 4 completa: seleccionar técnicas, diseñar pruebas, construir modelo y evaluar técnicamente, considerando todo el contexto y problemática.
29. Pedir fase 5 completa: evaluar resultados, revisar criterios, determinar cumplimiento del negocio e identificar iteraciones, considerando todo el proyecto.
30. En un mensaje que mezcla «fase 6» con tareas de fase 5, exigir primero terminar el modelo de fase 4 y todas las pruebas de fase 5, hacerlo entendible y avisar antes de fase 6.
31. Autorizar después explícitamente: **«AHORA HAS LA FASE 6»**. Se completó la entrega del proyecto correspondiente.
32. Pedir que el proyecto esté en GitHub y preguntar si había acceso; pedir ayuda para instalar/conectar la integración.
33. Confirmar conexión, escoger `proyecto-final-data-mining-minsa` y pedir que sea privado porque se compartirá con alguien más.
34. Autorizar el acceso local por dispositivo y la publicación. Se creó y verificó el repositorio privado en Gersagua18.
35. Solicitud actual: **«en el repo agrega todo el contexto que falta del chat en un .md, todo, pautas todo»**. Este documento, sus anexos y los enlaces desde los archivos de entrada responden a ella.

### Fuentes de formulación aportadas por el usuario

Se conservan como referencias históricas del pedido de delimitar el problema; no son datos CNV ni prueban las conclusiones del modelo:

- https://miasesordetesis.com/como-hacer-la-formulacion-del-problema-de-investigacion/
- https://aulaweb.unicesar.edu.co/pluginfile.php/504114/mod_resource/content/58/Unidad_1/1_Guia%20formulacion%20del%20problema.pdf
- https://www.indeed.com/orientacion-profesional/desarrollo-profesional/planteamiento-del-problema
- https://peru.unir.net/revista/derecho/problema-investigacion/
- https://www.tiktok.com/@drarosariomartinez/video/7342640555408624902?lang=es

El esquema indicado por el usuario fue «Interrogante + Variables/Relación + Población + Espacio + Tiempo», con viabilidad de responder a la pregunta. La petición posterior de eliminar «Recursos y viabilidad» del informe no implica que una pregunta inviable se vuelva aceptable; elimina ese apartado de presentación.

## 22. Alcance de los anexos y fuentes de este contexto

El anexo A reproduce el texto pegado que el usuario adjuntó para trasladar el primer chat. Incluye mensajes históricos de ambas partes y afirmaciones sobre versiones anteriores. Se conserva como material de contexto, sin convertir en hechos verificados de la entrega nueva las afirmaciones sobre `.mpp`, alternativas clínicas o fechas provisionales.

El anexo B conserva el contexto técnico previo, suprimiendo únicamente exceso de líneas vacías para legibilidad. Incluye frases antiguas sobre fase 6 pendiente; deben interpretarse con las decisiones vigentes de este documento.

El anexo C extrae del protocolo de despliegue la selección aplicada por serie, para localizar rápidamente el modelo de cada ámbito. Los archivos JSON/CSV originales siguen siendo la referencia de cálculo.

No se dispone de una exportación íntegra del otro chat ni de una recuperación de sus archivos ausentes. Este documento conserva todo el contexto aportado y comprobable de esta sesión y deja expresamente visibles sus límites. No incorpora instrucciones internas de la aplicación ni secretos de autenticación.


### Mensaje breve para iniciar otro chat con este repositorio

```text
Estamos continuando el proyecto académico de pronóstico CNV/MINSA del repositorio privado Gersagua18/proyecto-final-data-mining-minsa. Lee primero CONTEXTO_COMPLETO_DEL_CHAT.md y README.md; utiliza los informes, contratos y CSV de la fase que corresponda para comprobar cifras. Las seis fases están desarrolladas conforme al plan del proyecto. Conserva roles, cronograma 04/11–04/12/2026, selección con 2024, prueba 2025, contraste parcial 2026 y la demostración histórica desde mayo de 2026. Respeta las pautas de voz, formato y separación de fases. No inventes observados, resultados, aceptación institucional o cambios de alcance. Los anexos conservan historia; las decisiones vigentes están al principio. Continúa con el nuevo pedido que te indique, preservando el trabajo existente.
```

## Anexo A. Texto pegado del chat anterior

SHA-256 del adjunto original: `dab1eb86b323a04612e967f19be345c0624114f117754b26bbf5434e7b8707b3`. Transcripción del contenido aportado por el usuario:

```text
puedes hacer archivos de project?






Sí. Si te refieres a Microsoft Project, puedo crear un archivo XML compatible con Project con tareas, fechas, duraciones, dependencias, hitos y recursos. Luego puedes abrirlo en Project y guardarlo como .mpp.

¿De qué proyecto se trata y qué tareas o cronograma tienes?


en la carpeta de Proyecto_final_data, hare mi proyecto de data mining usando CRISP-DM, para esto debo identtificar un problema relacionada con una parte del minsa, y que podemos hacer con esa dara a que parte del minsa podemos ayudar, para eso esta el mapa de procesos del minsa, y usa el data set para ver cuales podemos aplicar y resolver, algunas suferencias son, puede ser natalidad, crecimiendo demografico, algo con sus intentos de embarazo o abortos, ve que datos hay, toda la info esta en la carpeta documentacion/fuentes.






Worked for 14m 8s



Ya revisé los tres archivos y analicé 5 065 065 registros de nacidos vivos, con 22 variables, desde enero de 2015 hasta mayo de 2026.

Mi recomendación es estudiar los perfiles maternos asociados al bajo peso al nacer para apoyar la priorización de intervenciones materno-neonatales del MINSA.

El problema sería identificar qué perfiles y territorios presentan mayor proporción de bajo peso y requieren revisión. Ayudaría a la Dirección de Salud Sexual y Reproductiva, vinculándose principalmente con PM03: Acceso a los Servicios de Salud y PM04: Evaluación del Desempeño del Sector Salud, según tu mapa.

Las opciones más viables son:
Tema	Qué podemos hacer
Bajo peso al nacer — recomendado	Identificar perfiles asociados mediante clasificación y análisis territorial.
Natalidad	Pronosticar nacidos vivos registrados por mes y departamento para apoyar la planificación.
Maternidad adolescente	Agrupar territorios según volumen y proporción de nacimientos de madres adolescentes.


Sobre embarazos y abortos: hay antecedentes reproductivos, pero no datos sobre intentos de concepción. Además, el campo de abortos y nonatos es combinado; no permite distinguirlos. Diccionario oficial.

Dejé la propuesta completa, con hallazgos, alternativas, objetivos y las seis fases de CRISP-DM, en:
- Propuesta en PDF
- Propuesta editable en Word
El análisis exploratorio está terminado; el entrenamiento de modelos queda para desarrollar el tema elegido.


  Edited 6 files+635-5perfilar_cnv.py+131-0perfilar_cnv.py+55-3generar_propuesta.py+407-0Show 3 more files

y cuales serian las problematicas en tu propuesta y sugerencia?






La problemática principal que recomiendo es el bajo peso al nacer y sus diferencias entre perfiles maternos y territorios. La minería de datos serviría para identificar esos patrones y aportar evidencia para orientar intervenciones.

Las tres opciones quedarían así:
Opción	Problemática	Qué aportaría el proyecto
Bajo peso al nacer — recomendada	Existen nacimientos con bajo peso y su proporción varía según edad materna y territorio.	Identificar perfiles asociados y territorios que merecen revisión por los equipos materno-neonatales.
Maternidad adolescente	Se registran nacimientos de madres de 10–19 años, con distinta concentración territorial.	Identificar grupos de territorios para apoyar la focalización de acciones de salud sexual y reproductiva.
Planificación de servicios	El volumen de nacidos vivos registrados cambia entre meses, años y departamentos.	Pronosticar esos volúmenes como insumo para planificar servicios materno-neonatales.


Para la primera opción, puedes formular el problema de esta manera:
En los registros CNV del Perú se observa una proporción de nacidos vivos con bajo peso que varía entre perfiles maternos y territorios. Se requiere caracterizar estas diferencias e identificar patrones que aporten evidencia para priorizar la revisión de intervenciones materno-neonatales del MINSA.

La evidencia inicial de nuestra revisión es:
- 325 466 registros con bajo peso, equivalentes al 6,43 % entre los pesos admitidos para la exploración.
- En madres de 10–14 años, la proporción observada fue 12,18 %; en madres de 20–34 años, 5,73 %.
La pregunta de investigación sería:
¿Qué características maternas y territoriales se asocian con el bajo peso al nacer en los registros CNV y cómo pueden apoyar la priorización de intervenciones materno-neonatales del MINSA?

Esta opción se vincula con PM03 — Acceso a los Servicios de Salud y PM04 — Evaluación del Desempeño del Sector Salud. Los datos permiten estudiar asociaciones; todavía no demuestran sus causas ni una falla de gestión del MINSA.


teniendo en cuenta el minsa y su mapa de proceso dime que hace y para que sirve






El MINSA dirige y orienta el sector salud del Perú. Define políticas y normas, coordina intervenciones y evalúa los servicios para mejorar la salud de la población.

Su mapa de procesos sirve para organizar ese trabajo: muestra qué actividades realiza el ministerio y qué resultados debe producir. Según el mapa que proporcionaste, los cuatro procesos misionales son:
Proceso	¿Qué hace?	¿Para qué sirve?
PM01. Gestión de Políticas y Regulación en Salud	Formula políticas, estrategias y normas sanitarias.	Orientar cómo debe actuar el sector salud frente a las necesidades de la población.
PM02. Gestión para la Asignación de Recursos en Salud	Gestiona mecanismos de financiamiento, personal, productos sanitarios, infraestructura y equipamiento.	Contar con los recursos necesarios para prestar servicios de salud.
PM03. Gestión para el Acceso a los Servicios de Salud	Impulsa promoción, prevención, recuperación y rehabilitación de la salud.	Mejorar el acceso de las personas a servicios integrales y de calidad.
PM04. Evaluación del Desempeño del Sector Salud	Realiza vigilancia, monitoreo y evaluación de políticas y servicios.	Conocer los resultados e identificar oportunidades de mejora.


El mapa también incluye procesos estratégicos, que orientan la planificación y el presupuesto, y procesos de soporte, que proporcionan personal, tecnología, comunicación y gestión documental.

Aplicado a nuestro proyecto de bajo peso al nacer:
- Qué haría: analizar los registros CNV para identificar perfiles maternos y territorios con mayor proporción de nacimientos con bajo peso.
- Para qué serviría: aportar evidencia para decidir dónde revisar necesidades y orientar intervenciones materno-neonatales.
- Qué procesos apoyaría: PM03, mediante información para la focalización de intervenciones, y PM04, mediante indicadores para su seguimiento.
- Quién podría utilizarlo: la Dirección de Salud Sexual y Reproductiva y los equipos regionales de salud materno-neonatal.
Por ejemplo, el proyecto podría mostrar que un territorio presenta una proporción elevada de bajo peso y un número considerable de casos. Esa información ayudaría al equipo del MINSA a investigar las necesidades del territorio y sustentar sus decisiones.


de lo anterior de tu propuesta y esad dos sugerencias dime que parte del mapa de proceos ayuda o serviria






Las tres opciones se vinculan con estas partes del mapa de procesos del MINSA:
Propuesta	Proceso al que ayudaría	¿Cómo serviría?
1. Perfiles maternos asociados al bajo peso al nacer	PM03: Gestión para el Acceso a los Servicios de Salud	Identificar perfiles y territorios que requieren revisión para orientar intervenciones materno-neonatales.
	PM04: Evaluación del Desempeño del Sector Salud	Monitorear la proporción de bajo peso por territorio, edad materna y período.
2. Focalización de nacimientos de madres adolescentes	PM03: Gestión para el Acceso a los Servicios de Salud	Aportar información territorial para orientar acciones de promoción y prevención en salud sexual y reproductiva.
	PM04: Evaluación del Desempeño del Sector Salud	Observar la evolución y distribución de los nacimientos registrados de madres adolescentes.
3. Pronóstico de nacidos vivos para la planificación de servicios	PM02: Gestión para la Asignación de Recursos en Salud	Proporcionar escenarios de nacimientos como insumo para planificar personal, infraestructura y equipamiento.
	PE01: Gestión Estratégica y Presupuestal	Apoyar la elaboración de planes y presupuestos con estimaciones por mes y departamento.


Para mi propuesta recomendada de bajo peso al nacer, puedes escribir:
El proyecto contribuirá principalmente al proceso PM03, Gestión para el Acceso a los Servicios de Salud, mediante la identificación de perfiles maternos y territorios que aporten evidencia para orientar intervenciones materno-neonatales. Complementariamente, apoyará al proceso PM04, Evaluación del Desempeño del Sector Salud, mediante indicadores para el seguimiento del bajo peso al nacer.



Planificación de servicios hemos elegido este tema puedes realizarme el diagrama de grant con toda la informacion que te proporicione






Worked for 10m 14s


<send_user_message_question_reply>
[{"questionItemId":"["request_user_input_async","call_41baabf39de849ac804e4f4730c18f6e",0]","question":"¿Qué fecha de inicio y de entrega tienen, y cuántos integrantes son? Mientras me indicas, prepararé un cronograma provisional de 8 semanas, organizado por semanas y con fechas reprogramables.","answer":"hoy, somos dos integrantes gersal rojas quijano y mayerling pancca ccalla"}]
</send_user_message_question_reply>








Viewed 2 images


Ya creé el diagrama de Gantt para planificación de servicios del MINSA, vinculado con PM02 y PE01.

Incluye 30 tareas, seis hitos y las seis fases de CRISP-DM, con dependencias, entregables y responsabilidades para Gersal Rojas Quijano y Mayerling Pancca Ccalla.
- Inicio: 9 de noviembre de 2026.
- Duración propuesta: 40 días laborables.
- Fin estimado: 7 de enero de 2027. Es ajustable porque todavía no definieron una fecha límite.
Archivos listos:
- Microsoft Project — archivo .mpp
- Diagrama de Gantt en PDF
- Cronograma editable en Excel
Comprobé el .mpp reabriéndolo en Microsoft Project y verifiqué las fórmulas del Excel.


  Edited 9 files+741-8plan_crisp_dm.json+102-0plan_crisp_dm.json+6-3generar_gantt.py+482-0Show 6 more files

la fecha es de 4 de noviembre a 4 de diciembre






Worked for 4m 54s



Viewed an image


Actualicé el cronograma del 4 de noviembre al 4 de diciembre de 2026, con 23 días laborables. Mantiene las 30 tareas y seis hitos, distribuyendo actividades en paralelo entre ambos integrantes.

Archivos actualizados y verificados:
- Microsoft Project (.mpp)
- Diagrama de Gantt en PDF
- Cronograma editable en Excel


  Edited 6 files+119-63plan_crisp_dm.json+14-4generar_gantt.py+51-34exportar_project.ps1+2-2Show 3 more files

realizame un informe tmb +El informe debe contener los siguientes ítems:
1. Descripción del Negocio (párrafo máximo de 5 líneas)
2. Descripción del Problema o necesidad del Negocio (párrafo de 20 Líneas)
3. Selección de Modelo DM (párrafo máximo de 2 líneas)
4. Plan de aplicación del Modelo CRIPS-DM (Cuadro de actividades y roles)






Worked for 3m 26s



Preparé el informe de dos páginas para planificación de servicios del MINSA, con los cuatro apartados solicitados:
1. Descripción del negocio: 5 líneas.
2. Problema o necesidad: un párrafo de 20 líneas.
3. Selección del modelo DM: 2 líneas.
4. Cuadro de actividades, roles y entregables, alineado al período 04/11–04/12/2026.
Verifiqué los límites de líneas en el PDF.
- Informe editable en Word
- Informe en PDF
- Informe en Markdown


  Edited 2 files+308-0generar_informe.py+300-0README.md+8-0

toma en cuenta ese tipo de letras la forma en que hagi, la caratula... y tmb mejora el texto recuerda que es un informe






Worked for 8m 53s



Viewed 6 images


Preparé una nueva versión de tres páginas, siguiendo el estilo de ESTADISTICA.docx: carátula con ambos logotipos, datos académicos, Times New Roman y márgenes similares.

Mejoré la redacción para darle un tono de informe académico y verifiqué los límites de 5, 20 y 2 líneas, además del cuadro de actividades y roles.
- Informe actualizado en Word
- Informe actualizado en PDF


  Edited 6 files+212-113generar_informe.py+92-56generar_informe.py+88-44generar_informe.py+1-1Show 3 more files

en el punto 2 de descripcion de la problematica, solo en las primeras 2 realmente dices algo de la problematica, lo demas so cosas de lso datos, mejora eso, habla mas de la problematica de como no se sabe que presupuesto dar y estas prediccion ayyudarian a gestionar mejor por necesidad, cambia ese parrafo con lo que te dije pero que tenga sentido






Worked for 3m 21s



Reescribí el punto 2 para centrarlo en cuánto presupuesto asignar y cómo distribuirlo según las necesidades previstas de cada territorio. Ahora explica los riesgos de asignar recursos insuficientes o excesivos y cómo los pronósticos ayudarían a sustentar esas decisiones.

El párrafo mantiene 20 líneas y el formato académico.
- Word actualizado
- PDF actualizado


  Edited generar_informe.py+18-18
file:///C:/Users/ASUS/Documents/CICLO%20VII/DATA%20MINING/Proyecto_final_data/Documentacion/cronograma/Gantt_Planificacion_Servicios_MINSA.pdf usa estre dpcumento y añádelo en el informe y correlaciona informacion con el punto 4 plan de aplicacion






Worked for 4m 57s



  Edited generar_informe.py+113-22
sigue






Worked for 2m 19s



Viewed an image


Ya incorporé las tres páginas del Gantt como anexo A y relacioné el punto 4 con sus 30 tareas, fechas, responsables y seis hitos.

El informe tiene seis páginas y mantiene la carátula, el formato académico y el párrafo presupuestal de 20 líneas.
- Informe completo en Word
- Informe completo en PDF


  Edited 3 files+61-7generar_informe.py+56-4generar_informe.py+3-1README.md+2-2
```


## Anexo B. Contexto técnico previo conservado

Instantánea anterior a esta actualización, con las decisiones técnicas y comprobaciones acumuladas. Las referencias a pendientes se leen históricamente.

```text
# Contexto del proyecto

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
```


## Anexo C. Selección aplicada en la demostración por ámbito

Origen mayo de 2026, 137 meses de historia. «Fijo» es la selección de fase 4 y «aplicado» es el reajuste de demostración, no el del contraste parcial.

| Nivel | Código | Ámbito | Fijo | Aplicado | Respaldo nuevo |
| --- | --- | --- | --- | --- | --- |
| departamental | 01 | Amazonas | ETS_A_Ad_A | ETS_A_Ad_A | No |
| departamental | 02 | Áncash | ETS_M_A_M | ETS_M_A_M | No |
| departamental | 03 | Apurímac | ETS_A_Ad_A | ETS_A_Ad_A | No |
| departamental | 04 | Arequipa | ETS_A_N_A | ETS_A_N_A | No |
| departamental | 05 | Ayacucho | ETS_A_Ad_A | ETS_A_Ad_A | No |
| departamental | 06 | Cajamarca | REF_12 | REF_12 | No |
| departamental | 07 | Callao | ETS_A_A_A | ETS_A_A_A | No |
| departamental | 08 | Cusco | REF_12 | REF_12 | No |
| departamental | 09 | Huancavelica | SARIMA_06 | SARIMA_06 | No |
| departamental | 10 | Huánuco | SARIMA_06 | SARIMA_06 | No |
| departamental | 11 | Ica | ETS_M_N_M | ETS_M_N_M | No |
| departamental | 12 | Junín | SARIMA_02 | SARIMA_02 | No |
| departamental | 13 | La Libertad | ETS_A_Ad_A | ETS_A_Ad_A | No |
| departamental | 14 | Lambayeque | ETS_A_N_A | ETS_A_N_A | No |
| departamental | 15 | Lima | ETS_M_A_M | ETS_M_A_M | No |
| departamental | 16 | Loreto | SARIMA_03 | SARIMA_03 | No |
| departamental | 17 | Madre de Dios | SARIMA_02 | SARIMA_02 | No |
| departamental | 18 | Moquegua | SARIMA_02 | SARIMA_02 | No |
| departamental | 19 | Pasco | SARIMA_06 | SARIMA_06 | No |
| departamental | 20 | Piura | ETS_A_N_A | ETS_A_N_A | No |
| departamental | 21 | Puno | ETS_M_A_M | ETS_M_A_M | No |
| departamental | 22 | San Martín | SARIMA_07 | SARIMA_07 | No |
| departamental | 23 | Tacna | SARIMA_05 | SARIMA_05 | No |
| departamental | 24 | Tumbes | SARIMA_03 | SARIMA_03 | No |
| departamental | 25 | Ucayali | SARIMA_03 | SARIMA_03 | No |
| nacional | PE | PERÚ | ETS_M_A_M | ETS_M_A_M | No |
