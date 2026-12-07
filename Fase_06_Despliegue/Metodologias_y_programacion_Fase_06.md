METODOLOGÍAS Y PROGRAMACIÓN — FASE 6

1. CRISP-DM, despliegue. Organizamos entrega, seguimiento y mantenimiento, informe final y revisión del proyecto. La aplicación local presenta los pronósticos y sus evaluaciones para facilitar la consulta territorial.

2. Reestimación con origen móvil y configuración fija. Conservamos los modelos elegidos con 2024 y reestimamos sus parámetros usando 137 meses hasta mayo de 2026. No buscamos candidatos con 2025 ni con objetivos futuros. La ventana DEMO2026 no tiene objetivos. Aplicación: programacion/generar_demostracion.py, API modelos_pronostico.py de fase 4 y datos_temporales.py de fase 3.

3. ETS, SARIMA y referencia estacional REF_12. ETS suaviza nivel, tendencia y estacionalidad; SARIMA modela dependencias y errores con diferencias y período anual. La referencia utiliza y(t-12). Ante fallo del ajuste o intervalo se aplica REF_12 y se registra causa. Resultado: 13 ETS contando Perú, 11 SARIMA y dos referencias; cero respaldos nuevos de demostración.

4. Incertidumbre nominal 95 %. Reutilizamos simulación condicional ETS (2 000 trayectorias con semilla), predicción condicional SARIMA y aproximación normal de diferencias estacionales de REF_12. Restricción no negativa y contención del punto. No se cambia el método por resultados de prueba. Cobertura nominal no es garantía futura. No sumamos límites como intervalo conjunto.

5. Indicadores de seguimiento, cuando existen observados. Error e = pronóstico - real; MAE = suma |e| / n; WAPE = 100 * suma |e| / suma real; sesgo porcentual = 100 * suma e / suma real; cobertura = 100 * número dentro del intervalo / n; amplitud media = suma (superior - inferior) / n. WAPE requiere volumen real positivo. No se calculan errores de junio–noviembre de 2026 sin observados. Los resultados de 2025 y del contraste provienen de fase 5, no del nuevo reajuste.

6. Trazabilidad por SHA-256. El contrato conserva ocho insumos y huella del programa y selección. Cada modelo tiene hash y cada ejecución una salida propia. SHA detecta cambios; no prueba la calidad estadística. La aplicación consulta agregados, sin enviar datos a servicios externos.

7. Consulta local sin servidor. programacion/generar_tablero.py integra las salidas de demostración con la evaluación histórica. tablero/index.html, estilos.css, datos.js y app.js funcionan mediante archivo local. La exportación CSV deja vacío el observado ausente; no usa ceros ficticios. Nacional y departamentos permanecen separados.

8. Verificación reproducible. programacion/verificar_despliegue.py reproduce 156 puntos e intervalos desde 26 artefactos, comprueba historia, referencia y hashes y conserva resultados/verificacion_despliegue.json. Sus volúmenes esperados fijan esta versión histórica; una fuente nueva requiere revisar esos controles. Las comprobaciones de navegador y de documentos se registran en resultados; sus utilidades temporales y generadores quedan fuera de la entrega.

9. Mantenimiento propuesto por versiones. Con fuente nueva repetimos fases 2 y 3, documentamos el corte y ventana, reajustamos en salida nueva y revisamos calidad, estabilidad, error e incertidumbre. La actualización se organiza por cortes y versiones identificadas. Si se cambia la selección por lo aprendido en 2025, se requiere una prueba posterior. No inventamos un umbral operativo acordado que no existe.

10. Archivos de consulta. Informe_Fase_06_Despliegue_MINSA, Manual_Uso_y_Actualizacion_MINSA e Informe_Final_Proyecto_MINSA en PDF, Word, Markdown y TXT; Sustentacion_Proyecto_MINSA.pdf/.pptx; Guion_Sustentacion.md/.txt. Los documentos explican las decisiones; las tablas CSV y contratos permiten contrastarlas.

Referencia: IBM, CRISP-DM, capítulo de despliegue. https://public.dhe.ibm.com/software/analytics/spss/documentation/modeler/14.2/es/CRISP-DM.pdf

Revisión integral: 07/12/2026. Se mantiene el corte CNV de mayo de 2026.
