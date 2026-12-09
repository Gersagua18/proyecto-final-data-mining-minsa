# Piloto CRISP-DM de maternidad adolescente en el Perú

**Resultado vigente para el trabajo.** La selección territorial entre ETS, SARIMA y REF_12 estima un cierre nacional de **44 198 nacimientos**. Su WAPE histórico de junio–diciembre es **8,25 %**. El desarrollo inicial sirvió de punto de comparación antes de ampliar las configuraciones. [Comparación ampliada](#comparación-ampliada-de-configuraciones)

## 1. Comprensión del problema

Al finalizar mayo, interesa estimar cuántos nacimientos de madres de 10 a 19 años se registrarán durante los siete meses restantes en cada departamento. Esta previsión sirve de referencia al revisar la programación territorial de consejería y seguimiento posparto. La medida principal de utilidad es el error absoluto del cierre anual por territorio frente a repetir el volumen del mismo periodo del año anterior.

## 2. Comprensión de los datos

El CNV utilizado abarca de enero de 2015 a mayo de 2026. De 5 065 065 registros, 667 429 cumplen el criterio de edad: 26 072 de madres de 10–14 años y 641 357 de madres de 15–19. En 1 020 de estos registros se desconoce el departamento de domicilio. La unidad de análisis es un nacido vivo. La residencia materna permite estimar volúmenes territoriales, mientras que la planificación de un establecimiento específico requeriría conocer el lugar de atención.

| Periodo | 10–14 años | 15–19 años | Total nacional |
| --- | ---: | ---: | ---: |
| 2015 | 1 910 | 62 641 | 64 551 |
| 2024 | 2 063 | 45 202 | 47 265 |
| 2025 | 1 908 | 42 236 | 44 144 |
| Enero–mayo de 2026 | 786 | 18 023 | 18 809 |

## 3. Preparación

Se verifica la huella SHA-256 del archivo de origen y se filtra la edad cumplida al nacimiento, incluyendo ambos extremos. El [panel mensual](panel_mensual_por_edad.csv) reúne 137 meses para cada uno de los 25 territorios y una serie adicional de domicilio desconocido. Conserva ambos grupos de edad, incluidos los meses con cero registros. El total nacional los incluye a todos.

## 4. Modelado del piloto inicial

Se pronostica el total de 10–19 años por territorio. Al corte de mayo se comparan tres métodos: repetir el total de junio–diciembre anterior, ajustarlo según el cambio interanual registrado entre enero y mayo, y aplicar suavizamiento exponencial estacional con tendencia amortiguada (ETS). Para cada territorio se elige el método con menor suma de errores absolutos en los dos ejercicios anteriores, siempre con el mismo corte de mayo. En caso de empate se prefiere la referencia simple. Un ajuste ETS fallido queda fuera de la selección. Se redondea la previsión de los siete meses y se suma al conteo observado.

## 5. Evaluación del piloto inicial

La [validación retrospectiva](validacion_2021_2025.csv) reproduce los cortes de mayo de 2021 a 2025. El grupo de domicilio desconocido se pronostica y evalúa por separado y queda fuera del promedio departamental. En 125 casos territoriales el error absoluto promedio bajó de 148,14 a **123,68 nacimientos**, una reducción del **16,5 %**. En 2022 fue mayor que la referencia (133,48 frente a 112,48). La clasificación entre aumento anual y estabilidad o descenso acertó en 101 de los 125 casos. Las pruebas usan un único extracto retrospectivo y podrían diferir de una ejecución con las versiones históricas disponibles en cada mayo.

## 6. Consulta y reproducción de las dos versiones

Para consultar la proyección vigente, abrir el [detalle por territorio y estrategia](comparacion_ets_sarima.csv), filtrar `anio = 2026` y `estrategia = ETS_SARIMA_REF` y leer las columnas `previsto_jun_dic` y `cierre`. La fila `ND` identifica los nacimientos de domicilio desconocido.

El [archivo de consulta del piloto inicial](pronostico_2026.csv), su [gráfico territorial](pronostico_territorial_2026.png) y sus [métricas por año](metricas.csv) documentan la primera selección de tres métodos.

La primera selección estimó 44 634 nacimientos en 2026. La comparación ampliada que se presenta a continuación dio lugar a la estimación vigente de 44 198. La verificación final de ambas proyecciones requiere el CNV con diciembre de 2026 completo.

Para reproducir desde la raíz de la rama con el entorno Python del proyecto:

```powershell
python Piloto_10_19/ejecutar.py "../proyecto-final-data-mining-minsa/Datos/Originales/DATOS_ABIERTOS_CNV_31052026.CSV"
```

## Comparación ampliada de configuraciones

Al repetir los mismos 125 casos con las seis especificaciones ETS y las ocho SARIMA del repositorio, y con REF_12 como referencia y primera opción en empates, el error absoluto medio fue de 98,70 nacimientos por territorio y año. El WAPE de junio–diciembre fue 8,25 %, frente al 10,34 % del piloto inicial y al 12,38 % de REF_12. Al añadir el ajuste interanual como candidato adicional el WAPE fue 9,24 %. La mejora agregada fue especialmente marcada en 2021. Esta comparación es retrospectiva y comparte las ventanas ya examinadas en el piloto.

Para mayo de 2026, la estrategia ETS/SARIMA/REF_12 eligió SARIMA en 11 territorios, ETS en 8 y REF_12 en 6. Su proyección nacional, incluyendo domicilio desconocido, fue de 44 198 nacimientos. Las salidas originales conservan la proyección inicial para comparación. Consultar las [métricas por estrategia y año](metricas_ets_sarima.csv) y el [detalle por territorio y estrategia](comparacion_ets_sarima.csv). Ejecutar `python Piloto_10_19/comparar_configuraciones.py` con el panel del piloto ya generado.
