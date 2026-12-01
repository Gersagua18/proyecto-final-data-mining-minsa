# Fase 4. Modelado

PLANIFICACIÓN DE SERVICIOS MATERNO-NEONATALES DEL MINSA MEDIANTE PRONÓSTICO DE NACIDOS VIVOS REGISTRADOS

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.

Corte CNV: 31/05/2026. Análisis: 30/11/2026.

## 1. Selección de técnicas de modelado

Nuestro problema es anticipar, a seis meses, el número mensual de nacidos vivos registrados por departamento de domicilio materno del Perú. Buscamos una referencia de volumen que apoye la planificación materno-neonatal vinculada con PE01 y PM02 del MINSA. En esta fase construimos los modelos y evaluamos su comportamiento técnico para elegir las configuraciones que después contrastaremos durante 2025.

### 1.1. Datos y unidad de modelado

Utilizamos los conteos preparados en la fase 3: 25 series territoriales, incluidos los 24 departamentos y Callao, y una serie nacional independiente. La fuente conserva 5 065 065 registros del CNV con corte de mayo de 2026. Los 9 181 domicilios desconocidos se mantienen en la contabilidad nacional; no los distribuimos entre departamentos ni entrenamos un modelo territorial para ellos.

Cada observación representa un territorio y un mes. El objetivo es nacidos_vivos; el código territorial identifica la serie y fecha_mes ordena su historia. No incorporamos atributos clínicos individuales, población, presupuesto ni variables que solo conoceríamos después del origen. El domicilio materno no identifica el hospital de atención y el conteo no es una tasa.

| Técnica | Papel en nuestro problema | Razón de selección |
| --- | --- | --- |
| Referencia estacional anual | Repite el valor del mismo mes del año anterior. | Establece el nivel de precisión que debe superar un modelo más complejo. |
| ETS | Actualiza nivel, tendencia y estacionalidad. | Permite representar cambios graduales y distintas amplitudes del patrón anual. |
| SARIMA | Modela dependencias temporales y diferencias ordinarias o anuales. | Permite contrastar una estructura basada en autocorrelaciones. |

### 1.2. Modelo de referencia

Aplicamos el método ingenuo estacional de período 12: ŷ(o+h|o) = y(o+h−12), para h = 1,…,6. Si el origen es diciembre de 2023, el pronóstico de marzo de 2024 es el conteo de marzo de 2023. Esta referencia utiliza información anterior al origen y permite medir si ETS o SARIMA aportan una mejora sobre la repetición anual. [1]

## 1.3. ETS: funcionamiento y configuraciones

ETS describe la serie mediante error (E), tendencia (T) y estacionalidad (S). El nivel resume la magnitud reciente; la tendencia representa su cambio y la estacionalidad recoge variaciones que se repiten cada doce meses. Elegimos esta familia porque puede adaptarse al descenso o aumento de los conteos sin exigir variables externas. [2]

A significa aditivo; M, multiplicativo; N, ausencia de tendencia; Ad, tendencia aditiva amortiguada. En una forma aditiva simple, el pronóstico combina nivel, tendencia acumulada y componente mensual. En la forma amortiguada reducimos progresivamente la aportación de la tendencia para evitar una extrapolación lineal indefinida.

Para ETS(A,A,A), una representación por innovaciones es: ŷ(t|t−1) = ℓ(t−1) + b(t−1) + s(t−12); e(t) = y(t) − ŷ(t|t−1). Los estados se actualizan con ℓ(t) = ℓ(t−1) + b(t−1) + αe(t), b(t) = b(t−1) + βe(t) y s(t) = s(t−12) + γe(t). α, β y γ controlan la respuesta a nueva información. En esta notación β es el coeficiente de innovación de la tendencia. [2]

| Código | Notación ETS | Qué permite contrastar |
| --- | --- | --- |
| ETS_A_N_A | (A,N,A) | Patrón anual aditivo sin tendencia. |
| ETS_A_A_A | (A,A,A) | Patrón aditivo con tendencia lineal. |
| ETS_A_Ad_A | (A,Ad,A) | Patrón aditivo con tendencia amortiguada. |
| ETS_M_N_M | (M,N,M) | Error y patrón anual proporcionales al nivel, sin tendencia. |
| ETS_M_A_M | (M,A,M) | Error y patrón proporcionales, con tendencia aditiva. |
| ETS_M_Ad_M | (M,Ad,M) | Error y patrón proporcionales, con tendencia amortiguada. |

Las variantes multiplicativas requieren una historia estrictamente positiva. Las tratamos como candidatas porque la variación puede cambiar con la magnitud territorial; no suponemos que sean superiores. Todas las series de entrenamiento utilizadas son positivas. Ajustamos sus parámetros y estados iniciales por máxima verosimilitud y comparamos el pronóstico fuera del ajuste. [3]

Limitamos la búsqueda a estas seis formas. No afirmamos haber examinado todas las combinaciones de ETS ni utilizamos una búsqueda automática ilimitada. La familia elegida depende del comportamiento de cada territorio durante la validación.

## 1.4. SARIMA: funcionamiento y configuraciones

SARIMA combina términos autorregresivos (AR), diferencias (I) y medias móviles de innovaciones (MA), tanto mensuales como estacionales. Lo elegimos para representar asociaciones entre meses próximos y entre observaciones separadas por doce meses. Su notación es (p,d,q)(P,D,Q)12. [4]

Usamos la expresión φ(B)Φ(B¹²)(1−B)ᵈ(1−B¹²)ᴰ y(t) = c + θ(B)Θ(B¹²)ε(t). B desplaza una observación hacia el pasado; p y P son órdenes AR; q y Q son órdenes MA; d y D indican diferencias ordinarias y anuales. La constante c se incluye solo en las dos configuraciones sin diferencias. La biblioteca estima los signos de sus coeficientes según su parametrización. [4, 5]

| Código | Orden (p,d,q) | Estacional (P,D,Q)12 | Constante |
| --- | --- | --- | --- |
| SARIMA_01 | (0,1,1) | (0,1,1)12 | No |
| SARIMA_02 | (1,1,0) | (0,1,1)12 | No |
| SARIMA_03 | (1,0,0) | (1,0,0)12 | Sí |
| SARIMA_04 | (1,0,1) | (1,0,0)12 | Sí |
| SARIMA_05 | (0,1,1) | (1,0,0)12 | No |
| SARIMA_06 | (1,1,0) | (1,0,0)12 | No |
| SARIMA_07 | (0,1,1) | (0,0,1)12 | No |
| SARIMA_08 | (1,1,1) | (0,1,1)12 | No |

Aplicamos una búsqueda acotada de ocho configuraciones que contrasta ausencia de diferencias, diferencia ordinaria y combinación ordinaria-anual. Los órdenes AR y MA son pequeños para limitar el número de parámetros con historias de 108 o 114 meses. La selección no representa el óptimo entre todos los SARIMA posibles.

Examinamos ACF, PACF y la prueba Dickey-Fuller aumentada sobre la historia inicial, como apoyo para interpretar las diferencias. No fijamos los órdenes únicamente por una prueba de estacionariedad: la decisión final utiliza el error de pronósticos de seis meses durante 2024. Las diferencias se aplican dentro del modelo y sus resultados se devuelven a la escala de nacimientos.

Implementamos SARIMA mediante SARIMAX, sin regresores exógenos. Activamos las restricciones de estacionariedad e invertibilidad de los componentes AR y MA. Estas restricciones no demuestran por sí solas que la serie original sea estacionaria. El ajuste por máxima verosimilitud utiliza la representación en espacio de estados. [5]

## 2. Diseño del plan de pruebas

### 2.1. Validación temporal con origen móvil

Aplicamos validación temporal con ventana de entrenamiento creciente y dos orígenes separados seis meses. En cada origen ajustamos el modelo con la historia disponible y generamos conjuntamente los seis pronósticos siguientes. No repartimos los meses al azar ni actualizamos el ajuste con observaciones del propio horizonte. [1]

| Uso | Historia hasta | Meses a pronosticar | Alcance |
| --- | --- | --- | --- |
| Validación 1 | Diciembre 2023; 108 meses | Enero–junio 2024 | Seleccionar configuración. |
| Validación 2 | Junio 2024; 114 meses | Julio–diciembre 2024 | Seleccionar configuración. |
| Reajuste de fase 4 | Diciembre 2024; 120 meses | Enero–junio 2025 | Guardar pronósticos sin calcular errores. |
| Prueba, fase 5 | Diciembre 2024 y junio 2025 | Dos semestres de 2025 | Evaluar la selección congelada. |
| Contraste, fase 5 | Diciembre 2025 | Enero–mayo 2026 | Contraste parcial de cinco meses. |
| Demostración, fase 6 | Mayo 2026 | Junio–noviembre 2026 | Demostración histórica sin objetivos observados en el corte. |

En el segundo semestre de validación incorporamos enero–junio de 2024 al entrenamiento porque ya transcurrieron al nuevo origen. Conservamos la misma configuración candidata entre ventanas y volvemos a estimar sus parámetros. Cada territorio aporta doce errores de validación; el conjunto territorial aporta 300 y la serie nacional, doce adicionales.

### 2.2. Separación de información

La API de ajuste solo recibe la historia de una serie y su origen. Los valores objetivo se comparan después de generar el pronóstico. La ejecución de selección admite únicamente los archivos de las dos ventanas de 2024 y bloquea las ventanas reservadas y los paneles completos. Así evitamos que información posterior entre en el cálculo de parámetros o en la elección.

Los objetivos de 2025 ya fueron construidos y verificados al preparar los datos, y existe un antecedente de modelado con validación 2024. Esta versión vuelve a ejecutar ese diseño sobre la preparación revisada; no es una evaluación ciega ni un estudio preregistrado. Durante esta fase no usamos los objetivos de 2025 o 2026 para ajustar, seleccionar o calcular métricas.

## 2.3. Métricas y regla de selección

Para un conjunto de n pronósticos definimos e(i) = y(i) − ŷ(i). Aplicamos las siguientes medidas para relacionar el error con el volumen de nacimientos y revisar la incertidumbre:

| Medida y fórmula | Interpretación en nuestro proyecto |
| --- | --- |
| MAE = Σ|e(i)| / n | Error absoluto medio, expresado en nacimientos por territorio-mes o por mes nacional. |
| WAPE (%) = 100 × Σ|e(i)| / Σy(i) | Error absoluto como porcentaje del volumen observado. Menor es mejor. Si el denominador fuera cero, no se define. |
| Mejora relativa (%) = 100 × (WAPEref − WAPEmod) / WAPEref | Reducción del error respecto a la referencia; no es porcentaje de nacimientos acertados. |
| Cobertura 95 (%) = 100 × Σ1[L(i) ≤ y(i) ≤ U(i)] / n | Proporción de valores observados dentro del intervalo nominal. |
| Amplitud media = Σ[U(i) − L(i)] / n | Anchura de las bandas en nacimientos. Una cobertura alta con bandas muy anchas puede ser poco informativa. |

Calculamos el WAPE territorial sumando los errores absolutos de los 25 ámbitos y dividiendo por su volumen conjunto. No promediamos sus porcentajes ni mezclamos la serie nacional en ese denominador. El WAPE conjunto da mayor influencia a los territorios de mayor volumen; por eso publicamos también la selección y los errores de cada territorio.

Un candidato es elegible solo si los dos ajustes convergen, sus parámetros y pronósticos son finitos y produce los doce resultados esperados. Elegimos el menor WAPE que supere estrictamente la referencia, con tolerancia numérica de 10⁻⁹ puntos porcentuales. En empate usamos MAE, menor complejidad estructural y, finalmente, código.

La complejidad se define como 0 en referencia; 2 + presencia de tendencia + amortiguación en ETS; p+q+P+Q+d+D + presencia de constante en SARIMA. Es un criterio de orden práctico para desempatar, no el número exacto de parámetros estimados. Con los mismos objetivos y n, MAE y WAPE ordenan igual a los candidatos.

Si ningún candidato mejora, mantenemos la referencia. Si el ganador falla al reajustarse hasta diciembre de 2024 o al producir sus intervalos, aplicamos la misma referencia sin buscar un nuevo ganador. Esta política se mantendrá en la prueba; los diagnósticos residuales no se usan para cambiar retrospectivamente la regla.

## 3. Construcción de los modelos

### 3.1. Ajuste y controles numéricos

Entrenamos por separado cada serie: no mezclamos filas de distintos departamentos en un único ajuste. Antes de estimar verificamos claves, orden, frecuencia mensual completa, origen, longitud y conteos finitos no negativos. No aplicamos limpieza clínica ni nuevas imputaciones: trabajamos con el resultado conciliado de la fase 3.

Para estabilizar el cálculo usamos z(t) = y(t) / c, donde c = max(media de la historia del origen, 1). Calculamos c únicamente con el entrenamiento de ese ajuste y multiplicamos las predicciones por c para volver a nacimientos. Este escalado no cambia el contenido del panel ni utiliza el horizonte futuro.

| Decisión aplicada | Especificación |
| --- | --- |
| Ajuste ETS | Estados iniciales estimados; optimizador L-BFGS-B; máximo 500 iteraciones. |
| Ajuste SARIMA | Máxima verosimilitud; L-BFGS; máximo 200 iteraciones; restricciones AR y MA activadas. |
| No convergencia | Registrar advertencia y rechazar el candidato para esa ventana. No aumentar iteraciones después de ver el resultado. |
| Conteos pronosticados | max(ŷ,0) para todas las técnicas. Sin redondeo al calcular métricas; redondeo solo para presentación. |
| Intervalos ETS | 2 000 trayectorias condicionales; semilla reproducible por nivel, serie y origen. |
| Reajuste final | Solo configuración elegida; 120 meses hasta diciembre de 2024. |

### 3.2. Ejecución realizada

Comparamos quince opciones por cada una de las 26 series: una referencia, seis ETS y ocho SARIMA. Las dos ventanas producen 780 ejecuciones de ajuste y 390 comparaciones por serie-configuración. Cuatro ejecuciones no resultaron elegibles por problemas de convergencia o parámetros: Pasco/SARIMA_01 en la primera ventana; San Martín/SARIMA_03 en la segunda; San Martín/SARIMA_08 en la primera; y nacional/SARIMA_01 en la primera.

Conservamos las advertencias, parámetros y resultados de cada ejecución. El AIC del entrenamiento se registra como información técnica, pero no se utiliza para sustituir el criterio de validación ni para comparar indiscriminadamente ajustes con distintas diferencias. Todos los resultados siguientes proceden de la ejecución de esta fase.

## 3.3. Diagnóstico de la historia inicial

Aplicamos Dickey-Fuller aumentada (ADF), con constante, hasta doce rezagos y elección de rezagos por AIC, usando exclusivamente enero de 2015–diciembre de 2023. Contrastamos la historia original, su primera diferencia, la diferencia anual y ambas diferencias. La hipótesis nula es presencia de raíz unitaria ordinaria; p < 0,05 aporta evidencia para rechazarla. No rechazarla no demuestra que la serie sea no estacionaria. [6]

| Transformación | Expresión | Series con p ADF < 0,05, de 26 |
| --- | --- | --- |
| Original | y(t) | 7 |
| Diferencia ordinaria | y(t) − y(t−1) | 17 |
| Diferencia anual | y(t) − y(t−12) | 12 |
| Diferencias combinadas | (1−B)(1−B¹²)y(t) | 22 |

La ADF no es una prueba específica de raíces estacionales. La acompañamos con autocorrelación (ACF) y autocorrelación parcial (PACF), hasta 24 rezagos; estimamos PACF con Yule-Walker sin ajuste. La ACF muestra relación por separación temporal y la PACF ayuda a separar la asociación directa de la mediada por otros rezagos. [6]

| Serie / transformación | p ADF | ACF rezago 1 | ACF rezago 12 |
| --- | --- | --- | --- |
| Nacional / original | 0,5932 | 0,729 | 0,209 |
| Nacional / ambas diferencias | 0,0077 | 0,064 | −0,466 |
| Moquegua / original | 0,1215 | 0,632 | 0,368 |
| Moquegua / diferencia ordinaria | < 0,0001 | −0,383 | 0,126 |

La historia nacional presenta persistencia de corto plazo; después de diferenciar ordinariamente aparece una asociación anual positiva de 0,599. En Moquegua observamos asociaciones positivas en la historia original y una ACF anual negativa de −0,576 tras la diferencia anual. Estas señales justifican contrastar distintas diferencias y componentes estacionales, pero también advierten que diferenciar puede introducir dependencias que el modelo debe explicar.

El diagnóstico comprende 104 combinaciones de serie y transformación y 2 496 pares de correlaciones ACF/PACF. Sus resultados completos acompañan la comparación de modelos. No afirmamos que todos los datos sean estacionarios ni que una única combinación de diferencias sea adecuada para todo el país.

## 4. Evaluación técnica del modelo

### 4.1. Precisión en la validación de 2024

Los siguientes resultados pertenecen a las ventanas utilizadas para seleccionar las configuraciones. Por tanto, describen el desempeño de validación y no responden todavía a la pregunta final sobre precisión durante 2025.

| Nivel / estrategia | n | MAE | WAPE (%) | Cobertura (%) | Amplitud 95 |
| --- | --- | --- | --- | --- | --- |
| Territorial / referencia | 300 | 105,59 | 8,14 | 97,33 | 695,61 |
| Territorial / selección | 300 | 50,70 | 3,91 | 100,00 | 443,96 |
| Nacional / referencia | 12 | 1 700,25 | 5,23 | 100,00 | 12 913,31 |
| Nacional / selección | 12 | 510,58 | 1,57 | 100,00 | 6 276,47 |

En el conjunto territorial, el WAPE disminuye de 8,14 % a 3,91 %, una reducción relativa de 51,99 %. El MAE baja de 105,59 a 50,70 nacimientos por territorio-mes. El resultado nacional se calcula por separado: su WAPE baja de 5,23 % a 1,57 %.

![Figura 1. Error por mes del horizonte en las dos ventanas de validación de 2024. Elaboración propia con los conteos de fase 3.](graficos/03_error_por_horizonte.png)

El WAPE territorial seleccionado es 3,63 % en el primer semestre y 4,20 % en el segundo. El error varía por origen y por horizonte; no interpretamos un promedio anual como garantía de precisión para cada mes o territorio.

## 4.2. Selección por territorio

Conservamos doce configuraciones ETS, once SARIMA y dos referencias entre los 25 ámbitos territoriales. No imponemos una misma familia a todo el país. La tabla muestra la configuración que efectivamente queda preparada después del reajuste final.

| Territorio | Configuración conservada | WAPE ref. (%) | WAPE sel. (%) | MAE sel. |
| --- | --- | --- | --- | --- |
| Amazonas | ETS_A_Ad_A | 6,95 | 5,35 | 22,97 |
| Áncash | ETS_M_A_M | 9,71 | 3,39 | 41,66 |
| Apurímac | ETS_A_Ad_A | 9,69 | 3,82 | 19,83 |
| Arequipa | ETS_A_N_A | 6,87 | 4,63 | 61,55 |
| Ayacucho | ETS_A_Ad_A | 10,55 | 4,91 | 35,11 |
| Cajamarca | REF_12 | 2,66 | 2,66 | 44,25 |
| Callao | ETS_A_A_A | 7,92 | 2,76 | 26,62 |
| Cusco | REF_12 | 4,68 | 4,68 | 67,08 |
| Huancavelica | SARIMA_06 | 19,68 | 7,06 | 30,51 |
| Huánuco | SARIMA_06 | 10,48 | 4,63 | 49,66 |
| Ica | ETS_M_N_M | 9,18 | 4,71 | 49,54 |
| Junín | SARIMA_02 | 3,92 | 3,23 | 50,32 |
| La Libertad | ETS_A_Ad_A | 4,09 | 3,25 | 61,59 |
| Lambayeque | ETS_A_N_A | 7,50 | 7,14 | 88,90 |
| Lima | ETS_M_A_M | 8,31 | 2,16 | 190,63 |
| Loreto | SARIMA_03 | 7,69 | 3,88 | 59,54 |
| Madre de Dios | SARIMA_02 | 7,81 | 4,56 | 13,66 |
| Moquegua | SARIMA_02 | 10,40 | 8,05 | 13,28 |
| Pasco | SARIMA_06 | 12,46 | 9,39 | 29,62 |
| Piura | ETS_A_N_A | 11,36 | 7,06 | 148,74 |
| Puno | ETS_M_A_M | 12,05 | 4,06 | 41,16 |
| San Martín | SARIMA_07 | 7,33 | 3,55 | 39,82 |
| Tacna | SARIMA_05 | 7,64 | 5,31 | 14,26 |
| Tumbes | SARIMA_03 | 26,44 | 10,83 | 30,49 |
| Ucayali | SARIMA_03 | 9,25 | 3,81 | 36,59 |

Cajamarca mantiene REF_12 porque ningún candidato elegible mejora su WAPE. En Cusco, SARIMA_02 fue el ganador de validación, pero no convergió al reajustarse con los 120 meses hasta diciembre de 2024. Aplicamos REF_12 como respaldo, sin cambiar la búsqueda ni seleccionar un segundo candidato después del fallo.

La configuración nacional, ETS_M_A_M, se analiza por separado.

## 4.3. Comparación gráfica territorial

![Figura 2. WAPE por departamento y Callao en la validación 2024. Cada par compara la referencia con la configuración conservada. Elaboración propia.](graficos/01_wape_por_territorio.png)

Las mayores diferencias entre los dos puntos indican más reducción del error frente a la referencia. Los puntos coincidentes de Cajamarca y Cusco muestran la decisión de conservarla. La mejora de selección se observa en 23 de los 25 ámbitos, aunque el nivel de error restante difiere entre territorios.

Tumbes conserva un WAPE de 10,83 % y Moquegua, de 8,05 %. Estos casos muestran por qué debemos revisar la escala local y los errores absolutos además del WAPE conjunto. Una mejora frente a la referencia no significa que el error sea pequeño para todas las decisiones de planificación.

## 4.4. Comportamiento de los pronósticos

![Figura 3. Observaciones y pronósticos de validación para Perú y Moquegua. La línea vertical separa las dos ventanas semestrales; la banda corresponde a la selección. Elaboración propia.](graficos/02_validacion_nacional_moquegua.png)

El modelo nacional representa mejor que la referencia el nivel observado durante 2024. En Moquegua persisten diferencias mensuales relevantes, pese a la mejora agregada de SARIMA_02. Elegimos mostrar también este territorio por su relación con el ámbito universitario y su menor escala de conteo; no lo utilizamos para cambiar las reglas de selección.

Cada tramo de seis meses se genera desde su propio origen. Por ejemplo, la estimación de junio no incorpora los valores observados de enero a mayo del mismo horizonte. En julio realizamos un nuevo ajuste con historia hasta junio. Por eso la figura representa dos pronósticos de seis pasos, no un ajuste actualizado mes a mes.

Los pronósticos son valores esperados y pueden ser decimales. Mantenemos esa precisión para medir el error; el redondeo se reserva a la presentación de cantidades. En las predicciones de todos los candidatos válidos no se observaron valores crudos negativos, por lo que la regla de no negatividad no cambió sus puntos.

## 4.5. Construcción y revisión de intervalos

Construimos intervalos nominales del 95 % para expresar incertidumbre alrededor del pronóstico. Sus supuestos y procedimientos son distintos según la técnica; los límites se expresan en nacimientos y se calculan con información de entrenamiento.

| Técnica | Método aplicado | Motivo y alcance |
| --- | --- | --- |
| Referencia | ŷ ± 1,95996 × σ; σ = raíz de la media de [y(t)−y(t−12)]². | Aproximación normal del error estacional histórico para horizontes de hasta doce meses. |
| ETS | Percentiles 2,5 y 97,5 de 2 000 trayectorias simuladas desde el último estado. | Representa la propagación del error según el ETS ajustado; semilla fijada por serie y origen. |
| SARIMA | get_forecast y conf_int(alpha=0,05). | Intervalo gaussiano de la distribución predictiva condicional del ajuste. |

En todos los casos recortamos los límites inferiores en cero y, si fuera necesario, ampliamos la banda para contener el pronóstico puntual. Este tratamiento común evita cantidades negativas, pero modifica la banda original; la denominación 95 % describe su nivel nominal, no una cobertura garantizada tras el ajuste.

Los intervalos seleccionados cubren los 300 valores territoriales y los doce nacionales de validación: 100 % observado. La referencia cubre 292 de 300 valores territoriales, equivalente a 97,33 %, y doce de doce nacionales. La amplitud media territorial seleccionada es 443,96 nacimientos, frente a 695,61 de la referencia; en nacional es 6 276,47 frente a 12 913,31.

La cobertura alta se obtiene en un año utilizado para seleccionar y con bandas en ocasiones amplias. No demuestra calibración independiente ni permite asegurar una probabilidad real de 95 % para cada futuro conteo. Tampoco incluye toda la incertidumbre sobre parámetros, selección de modelo, revisiones del CNV o cambios estructurales.

En la fase 5 mantendremos estos métodos y mediremos cobertura y amplitud sobre 2025. No estrechamos las bandas después de observar la validación. El valor práctico del intervalo dependerá de que su amplitud permita orientar una decisión concreta junto con otra información institucional.

## 4.6. Diagnóstico de residuos

Calculamos residuos del ajuste final hasta diciembre de 2024, expresados en nacimientos. En ETS usamos observado menos ajustado; en SARIMA, las innovaciones de predicción de un paso. En la referencia usamos diferencias anuales. Excluimos al menos el primer ciclo de doce meses en los ajustes para reducir el efecto de inicialización.

Aplicamos Ljung–Box a 12 y 24 rezagos. El estadístico es Q(m) = n(n+2) × Σ[r(k)²/(n−k)], con k = 1,…,m. Su hipótesis nula es ausencia de autocorrelación conjunta hasta m. En SARIMA descontamos p+q+P+Q grados; en ETS usamos model_df=0 como aproximación exploratoria, sin corrección completa de los estados. [7]

| Serie | Modelo | p Ljung–Box 12 | p Ljung–Box 24 |
| --- | --- | --- | --- |
| PERÚ | ETS_M_A_M | 0,0105 | 0,0059 |
| Moquegua | SARIMA_02 | < 0,0001 | 0,0009 |
| Amazonas | ETS_A_Ad_A | 0,2016 | 0,2567 |
| Cajamarca | REF_12 | < 0,0001 | < 0,0001 |

![Figura 4. Residuos y ACF de los modelos nacional y de Moquegua. La franja ACF es una referencia aproximada ±1,96/√n; no es una prueba simultánea. Elaboración propia.](graficos/04_residuos_y_acf.png)

Hay alertas p < 0,05 en al menos uno de los dos rezagos para 15 de las 26 series. No corregimos estas comparaciones múltiples; sus valores p son exploratorios. Los ejemplos nacional y de Moquegua conservan dependencia residual, por lo que no afirmamos que los errores sean ruido blanco ni que los intervalos estén plenamente justificados por ese supuesto.

Las alertas delimitan el uso de los modelos; mantenemos la regla de selección. Una futura mejora requerirá otra validación temporal.

## 4.7. Modelos preparados para la evaluación posterior

Una vez terminada la comparación fijamos la configuración de cada serie y reajustamos con enero de 2015–diciembre de 2024. Guardamos 26 modelos, su historia de entrenamiento, factor de escala, estados, parámetros, advertencias y huella de integridad. El origen de todos estos modelos es diciembre de 2024.

| Serie / ajuste | Parámetro | Valor estimado |
| --- | --- | --- |
| Perú / ETS_M_A_M | smoothing_level | 0,999900 |
| Perú / ETS_M_A_M | smoothing_trend | 0,019929 |
| Perú / ETS_M_A_M | smoothing_seasonal | 0,000037 |
| Moquegua / SARIMA_02 | ar.L1 | -0,395213 |
| Moquegua / SARIMA_02 | ma.S.L12 | -0,953007 |
| Moquegua / SARIMA_02 | sigma2 | 0,009666 |

Los coeficientes y estados se almacenan en la escala z = y/c. La varianza sigma2 de SARIMA corresponde a esa escala; para expresarla en conteos al cuadrado debe multiplicarse por c². La tabla presenta ejemplos, mientras que el reporte de parámetros conserva todos los valores, incluidos los estados iniciales de ETS.

Generamos 156 pronósticos para enero–junio de 2025: 25 territorios por seis meses y seis valores nacionales. Incluyen límites y origen, pero no objetivos ni métricas de prueba. Permiten transferir a la fase 5 exactamente la selección que salió de la validación.

### 4.8. Reglas que conservaremos en la fase 5

Evaluaremos primero enero–junio de 2025 con estos modelos. Para julio–diciembre reajustaremos la misma configuración con historia hasta junio de 2025. Para el contraste parcial de 2026 la historia llegará hasta diciembre de 2025. Esos nuevos datos podrán actualizar parámetros al nuevo origen, pero no se usarán para buscar otra configuración o redefinir la regla de selección.

Mantendremos la referencia como respaldo si un ajuste o sus intervalos fallan. Publicaremos la causa, el modelo realmente aplicado y sus errores, sin sustituir silenciosamente el resultado. No generamos en esta fase la demostración junio–noviembre de 2026, que corresponde al despliegue académico.

La serie nacional es independiente del panel territorial: no aplicamos reconciliación jerárquica. La suma de pronósticos territoriales puede diferir del pronóstico nacional, tanto por su modelado separado como por los domicilios desconocidos.

## 5. Programación, comprobaciones y cierre

### 5.1. Programas utilizados

| Programa | Función en nuestro trabajo |
| --- | --- |
| modelos_pronostico.py | Valida historia, ajusta referencia/ETS/SARIMA, pronostica, construye intervalos y extrae parámetros y residuos. |
| modelar.py | Ejecuta las dos ventanas de validación, registra candidatos, selecciona y reajusta; fija configuraciones y guarda modelos. |
| diagnosticar_historia.py | Calcula ADF, ACF y PACF sobre 2015–2023 y sus diferencias. |
| graficar_modelos.py | Elabora las cuatro figuras a partir de resultados y modelos ajustados. |
| verificar_modelos.py | Contrasta métricas, selección, parámetros, tiempo e intervalos reproducidos. |

Utilizamos Python 3.9.10, NumPy 2.0.1, pandas 2.2.2, SciPy 1.13.1, statsmodels 0.14.5, patsy 1.0.1 y Matplotlib 3.9.2. Ejecutamos los ajustes en dos procesos, con un hilo de cálculo numérico por proceso. El protocolo registra la semilla base 42 y su asignación determinista por serie y ventana. Las referencias web de la biblioteca pueden mostrar una versión posterior; las funciones aplicadas se comprobaron en la versión instalada.

### 5.2. Comprobaciones realizadas

Superamos 29 controles técnicos. Recalculamos con sumas independientes las métricas y la cobertura, reconstruimos la elegibilidad y la selección y contrastamos Ljung–Box con su fórmula. Volvimos a generar los 156 pronósticos e intervalos desde los modelos guardados. También comprobamos el rechazo de historia futura, meses ausentes, duplicados y conteos no válidos.

Gersael asume la programación y la gestión del trabajo; Mayerling, el análisis de los resultados. La interpretación técnica debe atender tanto al error conjunto como a los territorios con mayor incertidumbre. La selección y las conclusiones corresponden a la revisión conjunta del equipo.

### 5.3. Cierre de la fase

Completamos la selección de técnicas, el diseño de pruebas, la construcción y la evaluación técnica para selección. Los resultados de 2024 favorecen a la combinación territorial elegida frente a la referencia, pero todavía falta comprobar su desempeño en 2025 antes de responder a la pregunta del proyecto.

La fuente es un corte único de mayo de 2026. El análisis retrospectivo no permite acreditar qué registros estaban realmente disponibles en cada cierre histórico. La disponibilidad de certificados y los cambios de cobertura pueden influir en los conteos. Por ello no convertimos el pronóstico en demanda hospitalaria, presupuesto ni tasa poblacional sin datos adicionales.

## Referencias

[1] Hyndman, R. J., y Athanasopoulos, G. Forecasting: Principles and Practice, 3.ª ed. Capítulo 5: referencia estacional, validación temporal y precisión. https://otexts.com/fpp3/toolbox.html

[2] Hyndman, R. J., y Athanasopoulos, G. Forecasting: Principles and Practice, 3.ª ed. Capítulo 8: suavizamiento exponencial y modelos ETS. https://otexts.com/fpp3/exponential-smoothing.html

[3] statsmodels. ETSModel: componentes, inicialización, ajuste y predicción. https://www.statsmodels.org/stable/generated/statsmodels.tsa.exponential_smoothing.ets.ETSModel.html

[4] Hyndman, R. J., y Athanasopoulos, G. Forecasting: Principles and Practice, 3.ª ed. Capítulo 9: diferencias y modelos ARIMA estacionales. https://otexts.com/fpp3/arima.html

[5] statsmodels. SARIMAX: representación estacional, restricciones y estimación. https://www.statsmodels.org/stable/generated/statsmodels.tsa.statespace.sarimax.SARIMAX.html

[6] statsmodels. Prueba Dickey-Fuller aumentada y autocorrelación parcial. https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.adfuller.html y https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.pacf.html

[7] statsmodels. acorr_ljungbox: hipótesis, rezagos y grados del modelo. https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.acorr_ljungbox.html

[8] Rojas Paucar, W. (2026). Metodología CRISP-DM. Material del curso Data Mining, Universidad Nacional de Moquegua. Tareas de modelado: seleccionar técnicas, diseñar pruebas, construir y evaluar técnicamente.

[9] Ministerio de Salud. CNV, archivo DATOS_ABIERTOS_CNV_31052026.CSV y diccionario oficial, copias conservadas en el proyecto. Corte mayo de 2026. Informes y productos revisados de las fases 1, 2 y 3, con conciliación de 5 065 065 registros.

Consulta metodológica y ejecución: 30 de noviembre de 2026. Las tablas y figuras de resultados son elaboración propia sobre los productos de la fase 3; no se descargó un nuevo corte del CNV.
