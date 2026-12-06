# Pronóstico de nacidos vivos registrados — MINSA

Proyecto académico de Data Mining desarrollado mediante las seis fases de CRISP-DM. Comparamos ETS y SARIMA con una referencia estacional anual para pronosticar conteos mensuales por departamento de domicilio materno del Perú.

**Integrantes:** Gersael Rojas Quijano (gestor y programador) y Mayerling Dayana Pancca Ccalla (analista). Universidad Nacional de Moquegua, Ingeniería de Sistemas e Informática, curso Data Mining, VII ciclo. Docente: Wildon Rojas Paucar.

## Continuar el proyecto con todo el contexto

Lee **[CONTEXTO_COMPLETO_DEL_CHAT.md](CONTEXTO_COMPLETO_DEL_CHAT.md)**: reúne las pautas del usuario, decisiones vigentes, solicitudes históricas, estado de las seis fases, resultados, límites y anexos del chat aportado. [CONTEXTO_PROYECTO.md](CONTEXTO_PROYECTO.md) conserva el registro técnico anterior.

## Ejecutar la demostración fase por fase

En Windows, abre **`Ejecutar_fases.cmd`**, elige un territorio (Enter para Moquegua) y pulsa Enter para avanzar entre fases. Usa el entorno Python indicado en [Reproducir los modelos](#reproducir-los-modelos).

Desde la terminal de VS Code, en la raíz del proyecto:

```powershell
./Ejecutar_fases.cmd --territorio Moquegua --pausa
./Ejecutar_fases.cmd --territorio PE
./Ejecutar_fases.cmd --listar
```

| Fase | Qué verás en pantalla |
| --- | --- |
| 1. Comprensión del negocio | Objetivo, territorio y referencia anual de comparación. |
| 2. Comprensión de los datos | Volumen, cobertura temporal y calidad según el perfil entregado. |
| 3. Preparación de los datos | Muestra de la serie agregada y ventanas de validación, prueba, contraste y demostración. |
| 4. Modelado | Comparación de los 15 candidatos en 2024 y ejecución del ajuste seleccionado para enero–junio de 2025. |
| 5. Evaluación | Observados y errores del primer semestre de 2025, más WAPE, MAE y cobertura recalculados para todo 2025 y enero–mayo de 2026. |
| 6. Despliegue | Ejecución del modelo reajustado a mayo de 2026 y seis pronósticos con intervalos nominales del 95 %. |

La demostración utiliza el perfil y los agregados entregados en las fases 2 y 3 y ejecuta los ajustes guardados en las fases 4 y 6. Para repetir el perfilado y la preparación desde los registros se requiere el CSV original. El horizonte de demostración no tiene observados en la fuente.

## Abrir la aplicación

Descarga o clona el repositorio y abre **[Fase_06_Despliegue/tablero/index.html](Fase_06_Despliegue/tablero/index.html)** en Chrome o Edge. En Windows puedes abrir `Abrir_proyecto.cmd`. El tablero funciona sin servidor y sin conexión a Internet; no necesita Python. Abrir el HTML dentro de la vista de archivos de GitHub muestra su código: para utilizarlo debes descargarlo con el resto de la carpeta.

El corte es **mayo de 2026**. Los seis meses de junio–noviembre de 2026 constituyen una demostración histórica: no tienen observaciones en esta fuente. La consulta distingue esa demostración de la prueba de 2025 y el contraste parcial de enero–mayo de 2026.

## Contenido

| Carpeta | Contenido |
| --- | --- |
| Fase_01_Comprension_Negocio | Problema, objetivos, criterios, responsables y cronograma XML/PDF para Project. |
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

Los informes también están en Word, Markdown y TXT. Los contratos y manifiestos conservan las huellas de los productos. `CONTEXTO_PROYECTO.md` reúne decisiones y antecedentes para continuar el trabajo.

## Datos y alcance

La fuente CNV contiene 5 065 065 registros y 22 campos, de enero de 2015 a mayo de 2026. Se conservan 137 meses por serie, 25 ámbitos territoriales y una serie nacional independiente. Los 9 181 domicilios desconocidos se incluyen en el nacional y se contabilizan aparte del panel territorial conocido.

El repositorio incluye datos agregados, modelos, resultados e informes. El CSV original de 857 244 174 bytes se conserva localmente y **no se versiona** aquí. Su procedencia, enlace y huella están en [Datos/Originales/README.md](Datos/Originales/README.md) y [Procedencia_CNV.json](Datos/Documentacion/Procedencia_CNV.json). El original es necesario para repetir desde la fuente las fases 2 y 3; no hace falta para abrir el tablero ni para verificar los modelos guardados. Tampoco se sube el entorno virtual de esta computadora.

Domicilio materno no identifica el hospital de atención. Los conteos no equivalen a tasas, camas, personal o presupuesto. Los pronósticos nacionales y territoriales no se reconcilian ni deben sumarse entre niveles.

## Resultados principales

En la prueba de 2025, el WAPE territorial conjunto es 4,22 % frente a 6,07 % de la referencia anual. Mejoran 17 ámbitos, seis empeoran y dos igualan. El contraste nacional de enero–mayo de 2026 es desfavorable: 1,77 % frente a 1,01 %. La cobertura territorial de 2025 es 98,67 %, con amplitud media de 423,80 nacimientos; el nivel nominal no garantiza calibración futura.

La demostración dispone de 26 modelos reajustados con 137 meses y 156 pronósticos. Se conservan selección y resultados anteriores por separado. La entrega pasó 90 controles de datos/modelos, 11 de interfaz (78 combinaciones de ámbito/período) y 25 documentales. Los registros están en `Fase_06_Despliegue/resultados/`.

La evaluación es retrospectiva con un único corte, sin fechas de inscripción ni instantáneas históricas; no se afirma prueba ciega o preregistro. Se completa el alcance académico, mientras que la utilidad institucional queda pendiente de evaluación con usuarios.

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
