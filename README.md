# Gestión de solicitudes académicas

Módulo pequeño para registrar y consultar solicitudes de estudiantes. El trabajo compara una versión inicial monolítica con una versión refactorizada que conserva las operaciones visibles y agrega controles de integridad.

## Requisitos

- Python 3.10 o superior.
- No requiere dependencias externas. Usa `sqlite3` y `unittest` de la biblioteca estándar.

## Ejecutar

Desde la carpeta del repositorio:

```text
python -m requests_manager
```

La aplicación crea `solicitudes.db` en el directorio actual. El menú permite registrar solicitudes, cambiar estado, asignar responsables, buscar y generar un conteo por estado. Los estados son `Pendiente`, `En revisión` y `Resuelta`.

## Pruebas

```text
python -m unittest discover -s tests -v
```

La suite verifica registro, cambio de estado, asignación, búsqueda, reporte, validación, errores de IDs y persistencia al reabrir una base temporal.

## Estructura

- `requests_manager/models.py`: estados y objetos de solicitud.
- `requests_manager/service.py`: reglas de aplicación y validación.
- `requests_manager/repository.py`: persistencia SQLite y consultas.
- `requests_manager/cli.py`: interfaz de consola.
- `tests/`: pruebas automatizadas.
- `docs/`: diagnóstico, arquitectura, revisión y evidencias.
- `main.tex`: informe agregado a la plantilla original; conserva las dependencias `aux.tex`, `portrait.tex` y `test2.png` del proyecto Overleaf. Los bloques de código usan `verbatim`.

## Hitos del TPI

Los tags requeridos están creados localmente: `estado-inicial`, `estadorefactorizado`, `etapa-diagnostico`, `etapa-refactoring`, `etapa-pruebas` y `etapa-docs`. Los commits no se publicaron. El enlace remoto es <https://github.com/GastonJacinto/tpi-ms2>; hay que hacer el push final antes de entregar para que allí se vean estos archivos y tags.
