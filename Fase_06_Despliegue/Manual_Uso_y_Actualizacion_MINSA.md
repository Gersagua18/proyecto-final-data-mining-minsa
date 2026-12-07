# Manual de uso y actualización

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Revisión integral: 07/12/2026.

## 1. Abrir y reconocer la consulta

Para consultar los resultados abrimos Abrir_proyecto.cmd en la raíz, Abrir_tablero.cmd en la fase 6 o directamente tablero/index.html con Chrome o Edge. El tablero funciona con los archivos locales y puede utilizarse sin servidor ni conexión a Internet.

La pantalla inicia en Moquegua y en la demostración histórica. La franja identifica el origen de mayo de 2026 y el horizonte junio–noviembre. La línea observada termina en mayo; los meses siguientes no tienen observación en este corte. «Sin observación» no representa cero nacimientos.

![Figura 1. Pantalla inicial de consulta.](graficos/tablero_escritorio.png)

Para trasladar la consulta basta copiar completa la carpeta de fase 6 y abrir index.html. Para entrenar de nuevo se necesita el proyecto completo y un entorno Python con las dependencias científicas. El tablero solo presenta agregados y no consulta registros individuales.

## 2. Consultar y exportar

| Control | Uso |
| --- | --- |
| Territorio | Uno de los 25 ámbitos o PERÚ como serie independiente. |
| Período | Demostración sin observaciones; prueba 2025 con 12; contraste parcial 2026 con cinco. |
| Contexto histórico | Meses recientes o toda la historia desde enero de 2015. |
| Referencia anual | Valor del mismo mes del año anterior. |
| Detalle mensual | Punto, límite inferior, superior y observado disponible. |
| Descargar CSV | Exporta el territorio y período, origen, horizonte y modelo. |
| Imprimir vista | Impresión del navegador; también permite guardar PDF. |
| Evaluación del modelo | MAE, WAPE, cobertura y amplitud de ambas estrategias. |

WAPE mide error absoluto respecto al volumen observado y MAE mide error absoluto medio en nacimientos. Menores valores indican menos error. La cobertura y amplitud complementan esta lectura; un sesgo neto pequeño puede compensar errores locales. La precisión de 2025 o del contraste no corresponde a los meses sin observados de la demostración.

Las advertencias forman parte del resultado: seis territorios empeoraron frente a la referencia en 2025 y el nacional empeoró en el contraste parcial de 2026. La mejoría conjunta no garantiza superioridad en todos los ámbitos.

## 3. Ejercicio con Moquegua

Elegimos Moquegua y la demostración histórica. El modelo es SARIMA_02, con 137 meses de historia. Para junio el pronóstico es 134,4 y el intervalo va de 96,7 a 172,1. El observado permanece sin dato porque la fuente termina en mayo.

| Mes de 2026 | Pronóstico | Inferior 95 % | Superior 95 % | Referencia |
| --- | --- | --- | --- | --- |
| Junio | 134,4 | 96,7 | 172,1 | 141,0 |
| Julio | 136,1 | 92,1 | 180,1 | 151,0 |
| Agosto | 139,7 | 87,1 | 192,2 | 152,0 |
| Septiembre | 145,8 | 87,1 | 204,5 | 149,0 |
| Octubre | 142,9 | 78,2 | 207,6 | 135,0 |
| Noviembre | 124,5 | 54,4 | 194,5 | 126,0 |

El total esperado es 823,3 y la referencia suma 854,0. Interpretamos los intervalos por mes y utilizamos el total esperado como referencia para la planificación de servicios y recursos.

La unidad es el departamento-mes según domicilio materno: 24 departamentos y Callao. El modelo nacional se estima por separado e incluye los domicilios desconocidos. Los pronósticos permiten analizar necesidades territoriales y orientar la planificación de servicios, capacidad, personal y presupuesto. No se impone que los pronósticos territoriales sumen el nacional.

Para examinar precisión cambiamos a Prueba de 2025 y abrimos Evaluación del modelo. Es otro período y otros orígenes. Evaluar junio–noviembre requiere conseguir observaciones y documentar su madurez de registro.

## 4. Reproducir la versión entregada

La consulta del tablero utiliza los resultados guardados. Para reproducir los modelos usamos Python 3.9.10 y las versiones de requirements.txt en la raíz. En otra computadora creamos un entorno propio e instalamos esas dependencias.

Instalación desde PowerShell en la raíz: python -m venv .venv_modelo. Después ejecutamos ./.venv_modelo/Scripts/python.exe -m pip install -r requirements.txt. Para recorrer el análisis con tablas abrimos Ejecutar_fases.cmd.

Desde PowerShell en la raíz del proyecto, el comando siguiente reproduce puntos e intervalos desde los modelos guardados y verifica los insumos. No busca nuevas configuraciones:

./.venv_modelo/Scripts/python.exe -B ./Fase_06_Despliegue/programacion/verificar_despliegue.py

Para recalcular la demostración sin sobrescribirla, elegimos una salida nueva. --proyecto recibe la raíz, --ventana el código y --salida la carpeta de repetición:

./.venv_modelo/Scripts/python.exe -B ./Fase_06_Despliegue/programacion/generar_demostracion.py --proyecto . --ventana DEMO2026 --salida ./Repeticiones/DEMO2026_revision

Construimos después su tablero con:

./.venv_modelo/Scripts/python.exe -B ./Fase_06_Despliegue/programacion/generar_tablero.py --proyecto . --fase6 ./Repeticiones/DEMO2026_revision

El generador prepara la aplicación y sus datos en la repetición. Copiamos también los informes de fase 6 si necesitamos sus enlaces documentales. El destino debe ser una carpeta nueva; si ya existe, el proceso se detiene antes de escribir.

## 5. Actualizar con una fuente nueva

Una fuente nueva se prepara como otra versión del proyecto. Registramos fecha, tamaño, huella y meses disponibles, repetimos la comprensión y preparación y revisamos los cambios de esquema, territorio y cobertura.

Los programas de fases 2 y 3 reproducen el corte de mayo de 2026 y sus ventanas. Para avanzar el corte se revisan sus rangos y el protocolo temporal en la versión nueva. La ventana de demostración debe terminar en el nuevo origen y describir seis meses futuros con objetivos_disponibles=False.

Ejecutamos generar_demostracion.py con --proyecto apuntando a la versión preparada, --ventana con su código y --salida con una carpeta nueva. Después usamos generar_tablero.py con esa versión y salida. Comprobamos los conteos, ajustes, intervalos y rótulos antes de sustituir una consulta aceptada.

El verificador entregado fija 137 meses y los volúmenes de mayo como pruebas de regresión de esta demostración. Otra fuente requiere adaptar los valores esperados al contrato nuevo y revisar las pruebas. No se exige que una versión actual conserve totales de la anterior.

Cambiar configuraciones por los errores de 2025 exige volver a modelado y definir una evaluación posterior. Ese año ya se utilizó para diagnosticar y no puede presentarse como nueva prueba independiente de una selección basada en sus errores.

## 6. Seguimiento e incidencias

| Señal | Respuesta |
| --- | --- |
| Tablero vacío | Verificar datos.js y app.js junto a index.html y JavaScript habilitado. |
| Sin observado | Revisar el corte; en la demostración es esperado, no sustituir por cero. |
| Fallo de ajuste | Consultar reajustes y motivo de respaldo; se aplica REF_12 según la regla. |
| Deterioro frente a referencia | Registrar ámbito, origen y horizonte; proponer evaluación posterior. |
| Huella diferente | Conservar versión anterior y recuperar una copia íntegra. |
| Sin fuente nueva | Mantener fecha histórica; no cambiar solo el rótulo. |

| Responsable | Función | Seguimiento previsto |
| --- | --- | --- |
| Gersael Rojas Quijano | Gestor y programador | Versiones, reajuste, tablero y comprobaciones técnicas. |
| Mayerling Dayana Pancca Ccalla | Analista | Calidad, interpretación territorial y contraste con referencia. |
| Ambos integrantes | Conclusiones y sustentación | Revisión del informe y propuesta de próximas iteraciones. |

Consultamos datos/pronosticos_demostracion.csv, resultados/reajustes_demostracion.csv, configuracion/contrato_demostracion.json, configuracion/modelos_demostracion.json y manifiesto_despliegue.json. La revisión mensual propuesta calcula MAE, WAPE, sesgo, cobertura y amplitud solo sobre meses con observación y madurez documentadas. El seguimiento contempla revisar criterios de uso y resultados con los responsables de planificación.
