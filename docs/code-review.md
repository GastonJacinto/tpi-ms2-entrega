# Revisión técnica del cambio

**Modalidad:** trabajo individual. **Fecha de la revisión técnica inicial:** 8 de noviembre de 2026. El checklist documenta el análisis del código y sus evidencias. La validación personal queda a cargo del autor del trabajo.

## Checklist aplicado

| Criterio | Resultado | Evidencia |
| --- | --- | --- |
| Las operaciones requeridas tienen casos automatizados | Cumple | `tests/test_requests.py`, 11 pruebas |
| Se rechazan campos vacíos y estados fuera del catálogo | Cumple | Validación en `service.py`; pruebas de rechazo |
| Las consultas usan parámetros para valores | Cumple | Sentencias `execute(..., values)` en `repository.py` |
| Las relaciones SQLite se hacen cumplir | Cumple | `PRAGMA foreign_keys = ON` y claves foráneas |
| Una operación fallida evita cambios parciales | Cumple | Asignación dentro de `with self._db`; prueba de ausencia de responsable huérfano |
| El servicio depende de un contrato y no de SQL | Cumple | `SolicitudRepository` y dependencia inyectable |
| Los resultados conservan un orden reproducible | Cumple | Búsqueda ordenada por ID |
| Datos de prueba evitan información personal real | Cumple | Nombres y correo `.test` sintéticos |
| Persistencia sobrevive al cierre y reapertura | Cumple | Prueba con archivo SQLite temporal |

## Feedback y correcciones

- La versión inicial asignaba siempre el área `Alumnos`. La versión final toma el área de la solicitud y la prueba lo verifica con `Biblioteca`.
- La versión inicial insertaba el responsable antes de confirmar que existía la solicitud. La versión final busca primero y usa una transacción; una prueba comprueba que no queden filas huérfanas.

## Criterios de aceptación

1. Las 11 pruebas terminan en `OK`.
2. El menú permite registrar, cambiar el estado, asignar, buscar por texto y consultar el reporte.
3. Una asignación inválida no persiste un responsable.
4. Los estados desconocidos y los IDs inexistentes producen errores explícitos.
5. El historial local conserva el tag inicial y los tags de etapas.
