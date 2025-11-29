# Proyecto: GitHub Issues desde Excel

Este proyecto permite cargar issues automáticamente desde un archivo Excel a un repositorio de GitHub utilizando la API de GitHub.

## Estructura inicial

- `src/` — Código fuente principal
- `config/` — Archivos de configuración
- `tests/` — Pruebas unitarias
- `.env.example` — Variables de entorno de ejemplo
- `requirements.txt` — Dependencias del proyecto
- `README.md` — Documentación principal

## Configuración rápida

1. Copia `.env.example` a `.env` y completa los valores necesarios.
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecuta el script principal para cargar issues desde tu Excel.

## Notas
- Se recomienda usar un token personal de GitHub con permisos de `repo`.
- El archivo Excel debe tener las columnas mínimas: `title`, `body` (puedes agregar más según tus necesidades).
