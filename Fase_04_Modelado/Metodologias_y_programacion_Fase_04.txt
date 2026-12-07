# Métodos y programación de la fase 4

Gersael Rojas Quijano y Mayerling Dayana Pancca Ccalla.
30 de noviembre de 2026. Corte CNV: mayo de 2026.

1. Relación con el problema
Pronosticamos conteos mensuales de nacidos vivos registrados por domicilio materno, a seis meses. La selección de técnicas responde a esta tarea temporal. El código del territorio identifica la serie; no es una variable numérica explicativa. No entrenamos clasificación, regresión clínica ni agrupamiento: esas tareas no responden a la pregunta acordada en fase 1.

2. Referencia estacional anual
Método: ingenuo estacional de período 12. Fórmula: pronóstico(o+h) = observado(o+h-12). Se aplica como comparación y respaldo porque representa el patrón anual sin optimizar parámetros. Para H=6 solo requiere meses conocidos al origen.

3. ETS
Método: modelos de suavizamiento exponencial en espacio de estados. Contrastamos seis configuraciones con error y estacionalidad aditivos o multiplicativos, y tendencia ausente, aditiva o amortiguada. Ajustamos estados iniciales y parámetros por máxima verosimilitud. Las formas multiplicativas exigen historia positiva. Explican el conteo mediante nivel, cambio y patrón mensual, sin variables futuras externas.

4. SARIMA
Método: autorregresión integrada con medias móviles estacionales. Notación: (p,d,q)(P,D,Q)12. Los órdenes indican dependencias ordinarias y anuales; d y D representan diferencias. Contrastamos ocho órdenes acotados. Usamos SARIMAX sin exógenas, con restricciones de estacionariedad/invertibilidad y máxima verosimilitud. No empleamos auto-ARIMA ni afirmamos una búsqueda exhaustiva.

5. Diagnóstico previo
Métodos: ADF con constante, máximo 12 rezagos y elección por AIC; ACF y PACF hasta 24 rezagos, PACF Yule-Walker sin ajuste. Usamos solo 2015-2023. ADF contrasta raíz unitaria ordinaria; p < 0,05 permite rechazar su hipótesis nula, sin demostrar ausencia de raíces estacionales. Examinamos original, diferencia ordinaria, anual y ambas. El diagnóstico orienta la interpretación; no decide por sí solo el modelo.

6. Plan de pruebas
Método: validación temporal con entrenamiento creciente. Ventana 1: historia hasta diciembre de 2023 (108 meses), horizonte enero-junio de 2024. Ventana 2: hasta junio de 2024 (114), horizonte julio-diciembre. Cada pronóstico se emite a seis pasos, sin actualizar con datos del propio horizonte. El ajuste solo recibe historia. Los objetivos 2025/2026 no entran en la selección. Los datos de esos períodos ya existen y fueron verificados en preparación; no presentamos el trabajo como prueba ciega.

7. Escalado y optimización
Aplicamos z=y/c; c=max(media del entrenamiento,1). Cada origen calcula su propio divisor. Las predicciones regresan a conteos multiplicando por c. ETS: máximo 500 iteraciones; SARIMA: L-BFGS, máximo 200. Un ajuste no convergente o no finito se registra y deja de ser elegible. No corregimos la búsqueda después de observar sus resultados.

8. Métricas y selección
MAE=sum(abs(real-pronóstico))/n; expresa nacimientos.
WAPE=100*sum(abs(real-pronóstico))/sum(real); expresa error relativo al volumen.
El WAPE conjunto territorial suma errores y conteos; no promedia porcentajes departamentales. Nacional se calcula aparte. Solo compiten candidatos válidos en ambas ventanas. Deben mejorar a REF_12 en más de 1e-9 puntos WAPE; desempate por MAE, complejidad estructural y código. Si no mejoran, referencia. Si el ganador falla al reajustar o al pronosticar con intervalos, referencia. Con igual conjunto de objetivos, WAPE y MAE tienen el mismo orden.

9. Intervalos nominales del 95 %
Referencia: normal aproximada con RMSE de diferencias anuales históricas. ETS: percentiles 2,5/97,5 de 2 000 trayectorias condicionales; semilla reproducible. SARIMA: distribución predictiva gaussiana vía get_forecast. Se recorta en cero y se contiene el punto. Cobertura=100*valores dentro/n; amplitud=media(límite superior-inferior). La cobertura observada no demuestra calibración. No se incluye toda la incertidumbre de parámetros y selección.

10. Residuos
Método: Ljung-Box a rezagos 12 y 24. Q(m)=n(n+2)*sum(r(k)^2/(n-k)). SARIMA descuenta p+q+P+Q grados; ETS usa cero como aproximación exploratoria. Se omite al menos un ciclo inicial. No se corrigen comparaciones múltiples y no se usa el diagnóstico para cambiar retrospectivamente la selección. Se detectaron alertas en 15 de 26 series.

11. Resultado técnico y transferencia
780 ajustes de validación, 390 comparaciones y cuatro ajustes no elegibles. Selección territorial: 12 ETS, 11 SARIMA y dos referencias. Nacional: ETS_M_A_M. Cajamarca no obtiene mejora; Cusco aplica respaldo por fallo de reajuste. WAPE territorial: 8,1361 % referencia y 3,9062 % selección. Son resultados de validación, no de prueba. Guardamos 26 modelos con historia hasta diciembre de 2024 y 156 pronósticos de enero-junio de 2025 sin objetivos. La fase 5 conservará configuraciones, actualizará parámetros al nuevo origen y aplicará la política de respaldo, sin nueva búsqueda.

12. Programación y reproducción
modelos_pronostico.py: API de ajuste, pronóstico, intervalos y parámetros.
modelar.py: experimento temporal, selección y modelos finales.
diagnosticar_historia.py: ADF, ACF y PACF.
graficar_modelos.py: cuatro gráficos del informe.
verificar_modelos.py: 29 controles, métricas independientes y reproducción de artefactos.
Las versiones y comandos están en LEEME.txt y programacion/requirements.txt. Los programas del análisis pertenecen a la entrega; la generación y revisión documental se mantiene en el área de trabajo.

Límites
El corte único no demuestra disponibilidad real de cada registro al cierre histórico. Los modelos nacional y territoriales son independientes; sus pronósticos no se reconcilian. El análisis territorial por domicilio materno aporta una referencia para la planificación de servicios y recursos. La fase 5 presenta la evaluación de 2025 y el contraste parcial de 2026.

Fuentes metodológicas
Hyndman y Athanasopoulos, Forecasting: Principles and Practice, capítulos 5, 8 y 9: https://otexts.com/fpp3/
Documentación oficial de statsmodels sobre ETSModel, SARIMAX, adfuller, pacf y acorr_ljungbox, citada con enlaces específicos en el informe. Versiones ejecutadas: Python 3.9.10, statsmodels 0.14.5, SciPy 1.13.1.

Revisión integral: 07/12/2026. Se mantiene el corte CNV de mayo de 2026.
