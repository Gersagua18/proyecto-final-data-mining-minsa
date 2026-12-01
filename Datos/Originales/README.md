# Fuente original del CNV

El original se conserva fuera de Git por su tamaño; los datos agregados, modelos y resultados sí están versionados.

- Archivo: `DATOS_ABIERTOS_CNV_31052026.CSV`.
- Corte: 31 de mayo de 2026.
- Procedencia: MINSA, Plataforma Nacional de Datos Abiertos.
- [Página de la fuente](https://www.datosabiertos.gob.pe/dataset/registros-de-nacidos-vivos-en-el-per%C3%BA-2026).
- Tamaño exacto: 857 244 174 bytes.
- SHA-256: `9872da47c0b39e086176ef88cb0b283594f206033f0f8c5f1a82a72aa159705a`.

Para repetir comprensión y preparación desde la fuente, consigue ese corte y coloca el archivo en esta carpeta. Comprueba su tamaño y SHA-256 antes de ejecutar los programas; una descarga de otro corte no reproduce esta versión. Si el portal ha reemplazado el corte, solicita al responsable del proyecto la copia original conservada.

En PowerShell:

```powershell
Get-FileHash -LiteralPath ./Datos/Originales/DATOS_ABIERTOS_CNV_31052026.CSV -Algorithm SHA256
```

El original no hace falta para abrir el tablero ni para verificar los 26 modelos guardados de demostración. Para las condiciones de reutilización consulta la fuente oficial; el repositorio no cambia la titularidad de datos o documentos de terceros.
