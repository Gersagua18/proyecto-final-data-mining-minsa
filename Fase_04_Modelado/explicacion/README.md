# Explicación de la fase 4 y cómo ejecutar el modelo

Proyecto de pronóstico de nacidos vivos registrados del MINSA. Guía de lectura y ejecución, añadida el 1 de diciembre de 2026. Trabajamos con el repositorio completo, porque la fase 4 utiliza la preparación de fase 3 y muestra después resultados de evaluación de fase 5.

## 1. Inicio rápido en esta computadora

Los modelos ya están entrenados y guardados. Para consultarlos:

1. Abre la carpeta del proyecto.
2. Entra en **Fase_04_Modelado**.
3. Haz doble clic en **Consultar_modelo.cmd**.
4. Cuando aparezca la lista, escribe **18** o **Moquegua** y pulsa Enter.
5. Revisa el modelo aplicado, los seis pronósticos, sus límites y la evaluación.
6. Prueba **PE** o **Perú** para el nacional. Escribe **0** para salir.

El acceso usa `.venv_modelo`, situado en la raíz del proyecto. Si estás en otra computadora, primero prepara Python y sus dependencias según el apartado 8. GitHub no incluye ese entorno local.

Para consultar el ejemplo desde PowerShell, abre la terminal en la **raíz del proyecto** y ejecuta:

```powershell
./Fase_04_Modelado/Consultar_modelo.cmd --territorio Moquegua
```

Esta opción carga el modelo ya entrenado y reproduce los resultados. No vuelve a buscar configuraciones ni cambia la selección.

## 2. ¿Qué hacemos en la fase 4?

En CRISP-DM, la fase 4 es **modelado**. Recibimos las series mensuales preparadas en fase 3 y construimos una regla estadística para estimar los siguientes seis meses. Comparamos alternativas, elegimos la configuración de cada ámbito y conservamos modelos que puedan ejecutarse después.

| Tarea de fase 4 | Qué hicimos en el proyecto |
| --- | --- |
| Seleccionar técnicas | Comparamos referencia anual REF_12, seis configuraciones ETS y ocho SARIMA. |
| Diseñar el plan de pruebas | Validamos con dos semestres de 2024, respetando el orden temporal. Reservamos 2025 para evaluación posterior. |
| Construir el modelo | Ajustamos las alternativas y guardamos la configuración elegida con sus parámetros aprendidos e historia. |
| Evaluar técnicamente | Revisamos error, convergencia, intervalos, residuos y reproducción de los resultados. |

CRISP-DM organiza el trabajo. ETS y SARIMA son las técnicas de pronóstico. Los programas Python realizan los cálculos. El archivo del modelo conserva el resultado del entrenamiento. Cada elemento cumple una función distinta dentro de la misma fase.

La evaluación posterior de los resultados y de los objetivos del negocio está en fase 5. La aplicación de consulta del despliegue está en fase 6, que ya fue desarrollada. Esta guía explica los modelos conservados en fase 4 y sus fechas originales.

## 3. ¿Qué es nuestro modelo y qué hace?

Un modelo es una regla estadística ajustada a los datos para producir estimaciones. En nuestro caso recibe el historial mensual de nacidos vivos registrados de un ámbito y devuelve seis cantidades esperadas, una por mes, junto con intervalos nominales de predicción del 95 %.

Por ejemplo, para Moquegua la entrada tiene 120 meses, de enero de 2015 a diciembre de 2024. El último mes utilizado es el **origen** del pronóstico: diciembre de 2024. Sus seis salidas corresponden a enero–junio de 2025.

La entrega tiene **26 modelos**: uno para cada uno de los 25 ámbitos territoriales (24 departamentos y Callao) y otro para el total nacional. Cada ámbito conserva su configuración; no aplicamos obligatoriamente la misma a todos.

| Elemento | Qué contiene o significa |
| --- | --- |
| Serie de entrada | Mes y conteo de nacidos vivos registrados, con identificación territorial. |
| Configuración | Estructura elegida, por ejemplo SARIMA_02. |
| Parámetros aprendidos | Valores estimados con la historia que permiten aplicar esa estructura. |
| Modelo entrenado | Configuración, ajuste, historia, origen y datos de integridad, guardados en un `.pkl.gz`. |
| Pronóstico | Cantidad esperada para un mes; puede tener decimales. |
| Intervalo | Límites de incertidumbre nominal, expresados en nacimientos. |

La variable es un **conteo por domicilio materno**. Los pronósticos permiten anticipar su evolución territorial y aportan una base cuantitativa para orientar la planificación de servicios, capacidad, personal y presupuesto.

El nacional es independiente e incluye domicilios desconocidos. No debemos sumarlo a los departamentos ni forzar que ambos pronósticos coincidan.

## 4. ¿Cómo funcionan las técnicas?

### 4.1. Referencia anual REF_12

Para un mes futuro repetimos el conteo del mismo mes del año anterior. Para enero de 2025, la referencia toma enero de 2024. Para febrero, toma febrero de 2024.

En el horizonte de seis meses usamos `pronóstico del mes = valor del mismo mes del año anterior`. Es una comparación transparente: un método más complejo debe aportar una mejora frente a ella. También sirve de respaldo cuando lo exige el protocolo.

### 4.2. ETS: suavizamiento exponencial

ETS representa la evolución mediante componentes que se actualizan con el historial:

- **Nivel:** volumen alrededor del cual se mueve la serie.
- **Tendencia:** dirección de crecimiento o disminución, si la configuración la incluye.
- **Estacionalidad:** variaciones que pueden repetirse durante los doce meses del año.
- **Error:** diferencia entre lo observado y lo que representa el modelo.

El ajuste determina cuánto cambian esas componentes con los datos. El suavizamiento reduce el peso de información más antigua. Después prolonga las componentes desde el origen para obtener el horizonte.

Los códigos permiten reconocer la estructura. En `ETS_M_A_M`, la primera M identifica error multiplicativo, la A una tendencia aditiva y la última M estacionalidad multiplicativa. Las formas multiplicativas expresan variaciones proporcionales al nivel y requieren datos positivos. `N` indica ausencia de tendencia y `Ad` una tendencia aditiva amortiguada. Probamos seis configuraciones, no todas las combinaciones posibles.

### 4.3. SARIMA: relaciones temporales y diferencias

SARIMA utiliza relaciones con valores y errores anteriores de la serie, y puede aplicar diferencias para representar cambios. Su parte estacional considera separaciones de doce meses porque los datos son mensuales.

Su notación es `(p,d,q)(P,D,Q)12`:

| Símbolo | Idea principal |
| --- | --- |
| p | Relación autorregresiva con valores anteriores de la serie transformada. |
| d | Número de diferencias ordinarias, por ejemplo entre meses consecutivos. |
| q | Relación con errores anteriores; la media móvil se refiere a errores del modelo. |
| P, D, Q | Componentes equivalentes para la estructura estacional anual. |
| 12 | Período anual de los datos mensuales; no es el horizonte del pronóstico. |

Moquegua utiliza **SARIMA_02: (1,1,0)(0,1,1)12**. Incluye una diferencia ordinaria, una diferencia anual, un término autorregresivo ordinario y uno de media móvil estacional. Los coeficientes se estiman con el historial; no se fijan a mano a partir de lo que deseamos pronosticar.

Estas relaciones no demuestran causas de los nacimientos. Describen un patrón estadístico temporal que se contrasta con observaciones posteriores.

## 5. ¿Cómo elegimos y guardamos cada modelo?

La selección utiliza dos horizontes de seis meses de **2024**. El primer ajuste termina en diciembre de 2023; el segundo, en junio de 2024. Se compara con los observados de cada semestre de validación.

Un candidato debe completar ambas ventanas con un ajuste válido y mejorar el WAPE de la referencia. Entre alternativas se ordena por WAPE, MAE, complejidad y código, según el protocolo. Si nadie mejora o falla el reajuste final o sus intervalos, se conserva REF_12 y se registra el motivo.

Se ejecutaron 780 ajustes de validación y 390 comparaciones de candidatos. La selección final territorial quedó en **12 ETS, 11 SARIMA y dos referencias**. Cajamarca conserva referencia por falta de mejora elegible; Cusco, por fallo del reajuste final de su candidato. El nacional utiliza ETS_M_A_M.

Terminada la selección con 2024, reajustamos la configuración conservada con enero de 2015–diciembre de 2024: **120 meses**. Ese resultado queda en `modelos/`. Así podemos volver a ejecutarlo sin entrenarlo de nuevo.

Los seis meses del mismo horizonte se generan desde un solo origen. Para pronosticar junio de 2025 desde diciembre de 2024 no añadimos los observados de enero–mayo de 2025. Cuando avanzamos al segundo semestre, se reestiman parámetros de la misma configuración con historia hasta junio; esa evaluación posterior está en fase 5.

## 6. ¿Qué hace el programa cuando lo corro?

El archivo `Consultar_modelo.cmd` abre `programacion/consultar_modelo.py`. Para el territorio elegido, el programa:

1. Busca la configuración fijada en `configuracion/seleccion_congelada.json`.
2. Comprueba la huella SHA-256 del artefacto guardado.
3. Carga el modelo y verifica origen, configuración e historia de 120 meses.
4. Ejecuta el pronóstico y sus intervalos con la semilla registrada.
5. Comprueba que coincidan con los resultados emitidos originalmente.
6. Muestra los seis meses y, si está la fase 5, añade los observados y las métricas ya calculadas allí.

Por eso la pantalla indica **«Reproducción desde el modelo: comprobada»**. Se está ejecutando el ajuste guardado para obtener sus salidas; no se realiza una nueva búsqueda de modelos.

Internamente, `modelos_pronostico.py` valida la continuidad mensual y los conteos, escala la historia por su media de entrenamiento y devuelve el pronóstico a nacimientos. Los modelos se implementan con statsmodels. ETS usa simulación condicional con 2 000 trayectorias para sus intervalos; SARIMA utiliza su distribución predictiva condicional. La referencia emplea una aproximación basada en errores estacionales. Se evita que los límites sean negativos.

Los intervalos son **nominales**, no límites garantizados. No sumamos los límites de los seis meses como si fueran un intervalo conjunto del semestre.

## 7. Ejemplo de salida: Moquegua

Al elegir 18 o Moquegua debe aparecer SARIMA_02, entrenamiento hasta diciembre de 2024 y estos valores aproximados:

| Mes | Pronóstico | Inferior 95 % | Superior 95 % | Observado posterior |
| --- | --- | --- | --- | --- |
| 2025-01 | 171,14 | 132,16 | 210,12 | 171 |
| 2025-02 | 155,71 | 110,20 | 201,21 | 159 |
| 2025-03 | 177,24 | 122,99 | 231,49 | 172 |
| 2025-04 | 166,62 | 105,95 | 227,29 | 172 |
| 2025-05 | 153,11 | 86,25 | 219,96 | 171 |
| 2025-06 | 152,57 | 80,20 | 224,94 | 141 |

Para enero, el punto 171,14 es una cantidad esperada. El intervalo nominal va de 132,16 a 210,12. El observado de 171 se incorporó después para evaluar: no entró como dato futuro al modelo de ese horizonte.

La pantalla también muestra el WAPE de **todo 2025**, que comprende dos semestres, no únicamente las seis filas anteriores. En Moquegua es aproximadamente 5,26 %, frente a 11,56 % de la referencia, con MAE de 8,08 nacimientos por mes.

WAPE = `100 × suma de errores absolutos / suma de observados`. MAE = `suma de errores absolutos / número de observaciones`. Menores valores indican menos error. WAPE 5,26 % no significa una garantía de «94,74 % de exactitud» para cada futuro nacimiento o mes.

La mejora de Moquegua no es universal: seis territorios empeoraron frente a la referencia en 2025, y el nacional empeoró en el contraste parcial de 2026. Esas observaciones siguen visibles en los informes y en la consulta que corresponda.

## 8. Cómo ejecutarlo en otra computadora

### 8.1. Descarga el proyecto completo

Accede al repositorio privado con una cuenta autorizada. Clónalo o descarga el ZIP y extráelo. Conserva las carpetas hermanas de las seis fases. Para ejecutar los modelos guardados no necesitas descargar primero el CSV individual de 857 MB; sí necesitas los archivos de modelos y datos agregados incluidos en el repositorio.

### 8.2. Prepara Python y las bibliotecas

El entorno original utiliza **Python 3.9.10**. Las versiones científicas fijadas son NumPy 2.0.1, pandas 2.2.2, SciPy 1.13.1, statsmodels 0.14.5, patsy 1.0.1 y Matplotlib 3.9.2. Para reproducirlo fielmente utiliza un intérprete de la versión del proyecto y las dependencias indicadas.

Abre PowerShell **en la raíz del repositorio**, donde se encuentra `requirements.txt`. En el Explorador puedes escribir `powershell` en la barra de dirección de esa carpeta y pulsar Enter.

Comprueba el intérprete:

```powershell
python --version
```

Si ya estás usando el entorno preparado de esta computadora, puedes continuar directamente con la consulta. Para una instalación nueva crea un entorno propio:

```powershell
python -m venv .venv_modelo
./.venv_modelo/Scripts/python.exe -m pip install -r ./Fase_04_Modelado/programacion/requirements.txt
```

No hace falta activar el entorno: los comandos llaman directamente a su Python. La carpeta virtual de otro equipo no sustituye esta instalación.

### 8.3. Ejecuta la consulta

Desde la misma raíz:

```powershell
./Fase_04_Modelado/Consultar_modelo.cmd --territorio Moquegua
./Fase_04_Modelado/Consultar_modelo.cmd --territorio PE
./Fase_04_Modelado/Consultar_modelo.cmd --listar
```

Para el menú interactivo:

```powershell
./Fase_04_Modelado/Consultar_modelo.cmd
```

También puedes ejecutar Python directamente:

```powershell
./.venv_modelo/Scripts/python.exe -B ./Fase_04_Modelado/programacion/consultar_modelo.py --territorio Moquegua
```

Para recibir los resultados como JSON:

```powershell
./.venv_modelo/Scripts/python.exe -B ./Fase_04_Modelado/programacion/consultar_modelo.py --territorio PE --json
```

Los comandos anteriores reproducen modelos guardados. Si solo quieres leer los resultados almacenados, sin cargar las bibliotecas científicas ni volver a pronosticar, utiliza un Python disponible:

```powershell
python -B ./Fase_04_Modelado/programacion/consultar_modelo.py --territorio Moquegua --solo-consulta
```

En ese modo la pantalla aclara que la reproducción no fue solicitada. Sigue comprobándose la integridad del artefacto, pero se leen los pronósticos guardados. No se debe presentar ese modo como una reproducción del cálculo.

## 9. Qué archivo sirve para cada cosa

Las rutas siguientes parten de `Fase_04_Modelado/`:

| Archivo o carpeta | Para qué sirve |
| --- | --- |
| `Consultar_modelo.cmd` | Acceso sencillo al menú y consulta por territorio. |
| `programacion/consultar_modelo.py` | Carga, explica y reproduce un modelo guardado. |
| `programacion/modelos_pronostico.py` | API que valida historia, ajusta, pronostica y calcula métricas. |
| `programacion/modelar.py` | Ejecuta el experimento completo y la selección; requiere una salida nueva. |
| `programacion/verificar_modelos.py` | Comprobaciones técnicas del experimento y sus resultados. |
| `programacion/requirements.txt` | Versiones de bibliotecas necesarias. |
| `configuracion/protocolo_modelado.json` | Candidatos y reglas del experimento. |
| `configuracion/seleccion_congelada.json` | Configuración elegida y artefacto de cada serie. |
| `modelos/` | Los 26 archivos entrenados `.pkl.gz`. |
| `predicciones/reservados_2025_S1_sin_objetivos.csv` | Seis pronósticos históricos por serie y sus intervalos, emitidos sin objetivos. |
| `resultados/` | Parámetros, comparaciones, diagnósticos y comprobaciones. |

Las rutas son relativas: en otra computadora funciona la carpeta clonada y no la ruta personal de quien desarrolló el proyecto.

## 10. Si quiero entrenar todo otra vez

Consultar un modelo guardado suele ser suficiente para revisar la entrega. Volver a entrenar ejecuta los 780 ajustes de validación y el reajuste final de las 26 series; tarda más y produce otra evidencia de ejecución.

`modelar.py` protege el experimento entregado: si ya existe `configuracion/contrato_ejecucion.json`, rechaza sobrescribirlo. No borres ese contrato para forzar una repetición. Prepara una carpeta nueva.

Ejemplo opcional desde PowerShell en la raíz. Estos pasos se ejecutan únicamente si deseas repetir el experimento completo:

```powershell
$raizProyecto = (Get-Location).Path
$carpetaNueva = Join-Path $raizProyecto 'Repeticiones/fase_4_modelado_revision'
if (Test-Path -LiteralPath $carpetaNueva) { throw 'Elige una carpeta nueva para conservar la repetición anterior.' }
New-Item -ItemType Directory -Path $carpetaNueva | Out-Null
Copy-Item -LiteralPath './Fase_04_Modelado/programacion' -Destination (Join-Path $carpetaNueva 'programacion') -Recurse
foreach ($subcarpeta in @('configuracion','modelos','resultados','predicciones','graficos')) {
    New-Item -ItemType Directory -Path (Join-Path $carpetaNueva $subcarpeta) | Out-Null
}
Copy-Item -LiteralPath './Fase_04_Modelado/configuracion/protocolo_modelado.json' -Destination (Join-Path $carpetaNueva 'configuracion/protocolo_modelado.json')
$faseTres = Join-Path $raizProyecto 'Fase_03_Preparacion_Datos'
./.venv_modelo/Scripts/python.exe -B (Join-Path $carpetaNueva 'programacion/modelar.py') --fase3 $faseTres --procesos 2
```

La salida queda en `Repeticiones/fase_4_modelado_revision`, separada de los modelos evaluados de la entrega. No necesitas el CSV original para repetir esta fase desde sus ventanas ya preparadas; para reconstruir esas ventanas desde cero sí se necesita la fuente.

Los tiempos, fechas y bytes comprimidos de una repetición pueden diferir. Las comparaciones científicas se realizan con el entorno fijado y tolerancias numéricas. Un experimento nuevo no debe reemplazar silenciosamente la selección utilizada para evaluar 2025.

## 11. Por qué veo 2025 y dónde está la demostración de 2026

| Consulta | Historia del modelo | Salida que muestra |
| --- | --- | --- |
| Fase 4, `Consultar_modelo.cmd` | Enero de 2015–diciembre de 2024, 120 meses. | Enero–junio de 2025, con evaluación posterior disponible. |
| Fase 6, tablero | Enero de 2015–mayo de 2026, 137 meses, para la demostración. | Junio–noviembre de 2026; además permite ver por separado prueba y contraste. |

La fase 4 conserva los artefactos que pronostican enero–junio de 2025 desde diciembre de 2024 para reproducir la prueba. La fase 6 contiene el modelo final de consulta, actualizado hasta mayo de 2026. Ambas entregas están completas.

Para abrir la demostración de fase 6, haz doble clic en `Abrir_proyecto.cmd` desde la raíz o abre `Fase_06_Despliegue/tablero/index.html`. El tablero no necesita Python para consultar los datos agregados guardados.

Junio–noviembre de 2026 es una demostración histórica desde el corte de mayo. No hay observados de ese horizonte en la fuente y no se calcula su precisión. Para un pronóstico actual hace falta un corte nuevo, preparación y una versión identificada.

## 12. Problemas frecuentes

| Situación | Qué revisar |
| --- | --- |
| No encuentra Python | Instala o selecciona el intérprete del proyecto; comprueba `python --version`. |
| Falta numpy, scipy o statsmodels | Instala `programacion/requirements.txt` con el mismo Python de `.venv_modelo` que vas a ejecutar. |
| No encuentra una ruta | Sitúa PowerShell en la raíz y conserva las carpetas del repositorio completo. |
| El territorio no se reconoce | Usa `--listar`; prueba 18, Moquegua o PE. |
| Cambié la carpeta de computadora | Crea un entorno nuevo; no reutilices una `.venv_modelo` copiada de otro equipo. |
| La huella del modelo no coincide | Conserva el archivo y recupera una copia íntegra del repositorio. No cambies el hash para ocultar el problema. |
| Rechaza entrenar porque existe el contrato | Repite en una carpeta nueva como indica el apartado 10. |
| Veo un resultado peor que la referencia | Es un hallazgo de evaluación. Lee fase 5; no cambies el modelo para ocultarlo. |
| Solo quiero revisar sin bibliotecas científicas | Usa `--solo-consulta` con Python; lee resultados almacenados y no reproduce el cálculo. |

## 13. Qué explicar en una exposición

«En fase 4 construimos modelos temporales para estimar nacidos vivos registrados por departamento a seis meses. Comparamos ETS y SARIMA con la repetición del mismo mes del año anterior. Elegimos configuraciones con 2024, conservamos 2025 para evaluación posterior y guardamos un modelo por ámbito. Para ejecutarlo abrimos Consultar_modelo.cmd, elegimos un territorio y reproducimos sus pronósticos con intervalos. Las métricas de evaluación delimitan su precisión; no afirmamos que una mejora conjunta garantice igual resultado en todos los territorios».

Esta explicación acompaña a los modelos existentes y no cambia sus datos, parámetros ni resultados. Para el detalle académico consulta [Informe_Fase_04_Modelado_MINSA.md](../Informe_Fase_04_Modelado_MINSA.md), la [guía del modelo y pruebas](../Guia_Modelo_Entrenado_y_Pruebas.md) y el [contexto completo](../../CONTEXTO_COMPLETO_DEL_CHAT.md).

Revisión integral: 07/12/2026. El recorrido Ejecutar_fases.cmd reúne las tablas de las seis fases y el estado actualizado de entrega.
