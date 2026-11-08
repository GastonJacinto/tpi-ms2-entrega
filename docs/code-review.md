# Revisión técnica del cambio

**Tipo:** revisión preparatoria asistida por IA. **Fecha:** 8 de noviembre de 2026. El estudiante debe confirmar el resultado y poder explicar cada observación antes de entregar; no se registra una revisión independiente de un compañero.

## Checklist aplicado

| Criterio | Resultado | Evidencia |
|---|---|---|
| Las operaciones requeridas tienen casos automatizados | Cumple | `tests/test_requests.py`, 11 pruebas |
| Se rechazan campos vacíos y estados fuera del catálogo | Cumple | Validación en `service.py`; pruebas de rechazo |
| Las consultas usan parámetros para valores | Cumple | Sentencias `execute(..., values)` en `repository.py` |
| Las relaciones SQLite se hacen cumplir | Cumple | `PRAGMA foreign_keys = ON` y claves foráneas |
| Una operación fallida evita cambios parciales | Cumple | Asignación dentro de `with self._db`; prueba de ausencia de responsable huérfano |
| El servicio depende de un contrato y no de SQL | Cumple | `SolicitudRepository` y dependencia inyectable |
| Los resultados conservan un orden reproducible | Cumple | Búsqueda ordenada por ID |
| Datos de prueba evitan información personal real | Cumple | Nombres y correo `.test` sintéticos |
| Persistencia sobrevive al cierre y reapertura | Cumple | Prueba con archivo SQLite temporal |
| El uso de IA está declarado y trazado | Cumple con acción pendiente | Ver `anexos/prompts-ia.md`; falta adjuntar/exportar evidencia visual del intercambio si la cátedra la solicita |

## Feedback y correcciones

- La versión inicial asignaba siempre el área `Alumnos`. La versión final toma el área de la solicitud y la prueba lo verifica con `Biblioteca`.
- La versión inicial insertaba el responsable antes de confirmar que existía la solicitud. La versión final busca primero y usa una transacción; una prueba comprueba que no queden filas huérfanas.
- La conexión inicial no activaba las claves foráneas de SQLite. La versión final las activa al abrir la base.
- La versión inicial duplicaba estudiantes para el mismo email. La versión final busca y reutiliza el registro existente dentro de la transacción.
- La consulta y la conversión de filas estaban mezcladas en `buscar`. La versión final extrae el mapeo a `_map_solicitud`.

## Criterios de aceptación

1. Las 11 pruebas terminan en `OK`.
2. Las cuatro operaciones centrales se pueden ejecutar desde la CLI.
3. Una asignación inválida no persiste un responsable.
4. Los estados desconocidos y los IDs inexistentes producen errores explícitos.
5. El historial local conserva el tag inicial y los tags de etapas.

## Pendientes antes de entrega

Confirmar el informe, completar integrante/comisión y reflexión propia, hacer una demostración manual de CLI y adjuntar capturas o exportación del intercambio de IA. No se ejecutó una prueba de carga ni una revisión por pares independiente.
