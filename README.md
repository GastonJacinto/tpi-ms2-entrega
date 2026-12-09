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

El historial permite comparar el prototipo del tag [estado-inicial](https://github.com/GastonJacinto/tpi-ms2-entrega/tree/estado-inicial) con la versión final del tag [estadorefactorizado](https://github.com/GastonJacinto/tpi-ms2-entrega/tree/estadorefactorizado).

- [etapa-diagnostico](https://github.com/GastonJacinto/tpi-ms2-entrega/tree/etapa-diagnostico): diagnóstico de la versión inicial.
- [etapa-refactoring](https://github.com/GastonJacinto/tpi-ms2-entrega/tree/etapa-refactoring): separación de responsabilidades y correcciones de integridad.
- [etapa-pruebas](https://github.com/GastonJacinto/tpi-ms2-entrega/tree/etapa-pruebas): pruebas y salidas de ejecución.
- [etapa-docs](https://github.com/GastonJacinto/tpi-ms2-entrega/tree/etapa-docs): informe fuente y documentación técnica.

La declaración de uso de IA y la evidencia del intercambio se encuentran en el informe académico.
