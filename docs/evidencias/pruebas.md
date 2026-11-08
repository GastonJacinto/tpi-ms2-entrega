# Evidencias de pruebas

Las dos suites se ejecutaron con Python 3.14.0 y `unittest`, usando la biblioteca estándar.

## Versión inicial

Se extrajo el tag `estado-inicial` en una carpeta temporal y se ejecutó:

```text
python -m unittest discover -s tests -v
```

Resultado: 6 pruebas, todas aprobadas. La salida completa está en [`pruebas-iniciales.txt`](pruebas-iniciales.txt).

## Versión refactorizada

Desde la raíz del repositorio se ejecutó:

```text
python -m unittest discover -s tests -v
```

Resultado: 11 pruebas, todas aprobadas. Incluyen alta, cambio de estado, asignación, búsqueda, reporte, validación, persistencia y manejo de IDs inexistentes. La salida completa está en [`pruebas-finales.txt`](pruebas-finales.txt).

## Evidencia complementaria

También se inició la CLI y se eligió la opción de salida. No se hizo una prueba de carga, compatibilidad con un servicio institucional ni medición de cobertura.
