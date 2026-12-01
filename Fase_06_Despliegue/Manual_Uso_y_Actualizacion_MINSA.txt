# Manual de uso y actualización

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Análisis: 30/11/2026.

## 1. Abrir y reconocer la consulta

Abrimos Abrir_tablero.cmd dentro de Fase_06_Despliegue, o tablero/index.html con Chrome o Edge. No requiere servidor ni conexión a Internet: los datos agregados y gráficos están en la misma carpeta. Conservamos la estructura para que funcionen los enlaces a los informes.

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

El total esperado es 823,3 y la referencia suma 854,0. No sumamos límites como intervalo conjunto ni convertimos esos conteos automáticamente en camas o profesionales.

La unidad es el departamento-mes según domicilio materno: 24 departamentos y Callao. El modelo nacional se estima por separado e incluye los domicilios desconocidos. No representa el establecimiento del parto ni una tasa poblacional; tampoco permite deducir camas, personal o presupuesto mediante una conversión automática. No se impone que los pronósticos territoriales sumen el nacional.

Para examinar precisión cambiamos a Prueba de 2025 y abrimos Evaluación del modelo. Es otro período y otros orígenes. Evaluar junio–noviembre requiere conseguir observaciones y documentar su madurez de registro.

## 4. Reproducir la versión entregada

Abrir el tablero no entrena modelos. Para reproducir utilizamos .venv_modelo en la raíz. Este entorno corresponde a esta computadora; en otra creamos uno nuevo e instalamos las versiones de requirements_modelado.txt de fase 4.

Desde PowerShell en la raíz del proyecto, el comando siguiente reproduce puntos e intervalos desde los modelos guardados y verifica los insumos. No busca nuevas configuraciones:

./.venv_modelo/Scripts/python.exe -B ./Fase_06_Despliegue/programacion/verificar_despliegue.py

Para recalcular la demostración sin sobrescribirla, elegimos una salida nueva. --proyecto recibe la raíz, --ventana el código y --salida la carpeta de repetición:

./.venv_modelo/Scripts/python.exe -B ./Fase_06_Despliegue/programacion/generar_demostracion.py --proyecto . --ventana DEMO2026 --salida ./Repeticiones/DEMO2026_revision

Construimos después su tablero con:

./.venv_modelo/Scripts/python.exe -B ./Fase_06_Despliegue/programacion/generar_tablero.py --proyecto . --fase6 ./Repeticiones/DEMO2026_revision

El generador copia la aplicación, sus datos y logo. Para los enlaces documentales de una repetición copiamos también los informes de esta fase. Cargamos únicamente los modelos verificados del proyecto. La reproducción no exige que el archivo comprimido tenga el mismo hash de otro entrenamiento; se compara la integridad de cada versión y la correspondencia de sus pronósticos.

## 5. Actualizar con una fuente nueva

Guardamos la fuente nueva, fecha, tamaño, huella y cobertura, sin reemplazar el CSV original. Repetimos comprensión y preparación de datos. Revisamos esquema, territorio, registros atrasados y meses incompletos. Una ausencia mensual no se rellena con cero por conveniencia.

El nuevo protocolo temporal debe incluir una ventana de uso demostracion, origen igual al corte disponible, seis pasos futuros y objetivos_disponibles=False. La historia termina en ese origen y las entradas describen el horizonte. La política de modelos de fase 4 acompaña a esa versión.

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

Consultamos datos/pronosticos_demostracion.csv, resultados/reajustes_demostracion.csv, configuracion/contrato_demostracion.json, configuracion/modelos_demostracion.json y manifiesto_despliegue.json. La revisión mensual propuesta calcula MAE, WAPE, sesgo, cobertura y amplitud solo sobre meses con observación y madurez documentadas. La aceptación institucional y umbrales operativos requieren una revisión aún no realizada.
