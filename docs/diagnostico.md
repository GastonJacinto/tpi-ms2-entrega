# Diagnóstico de la versión inicial

## Alcance y evidencia

Se revisó la revisión marcada por el tag `estado-inicial`, que contiene la primera versión ejecutable del gestor. La inspección se hizo sobre `requests_manager.py`; las ubicaciones corresponden a ese commit. La versión inicial pasó seis pruebas automatizadas con SQLite en memoria. Las observaciones describen riesgos de diseño y un defecto de integridad reproducible, no fallas hipotéticas de seguridad.

| ID | Evidencia en la versión inicial | Debilidad / impacto | Prioridad |
|---|---|---|---|
| DT-01 | `Solicitudes`, líneas 25–101 | Una clase crea el esquema, valida, ejecuta SQL, arma resultados y cuenta estados. Un cambio de persistencia afecta reglas y consultas. | Alta |
| DT-02 | `registrar`, línea 49 | Seis argumentos posicionales relacionados describen una solicitud. Facilita invertir u omitir valores al agregar campos. | Media |
| DT-03 | `__init__` y métodos 28–100 | El servicio construye y usa directamente `sqlite3.Connection`; no permite cambiar el mecanismo de persistencia sin editar reglas de negocio. | Alta |
| DT-04 | `asignar_responsable`, línea 72 | El área del responsable queda fijada a `"Alumnos"`, aunque la solicitud pertenezca a otra área. El dato persistido puede ser falso. | Alta |
| DT-05 | `asignar_responsable`, líneas 72–76 | Se inserta al responsable y se confirma la transacción antes de comprobar si la solicitud existe. Una asignación inválida deja un registro huérfano. | Alta |
| DT-06 | `registrar`, líneas 52–58 | Cada registro crea otra fila de estudiante, incluso si el correo ya existe. Se duplican datos de la misma persona y se complica mantenerlos consistentes. | Media |
| DT-07 | `buscar`, líneas 79–92 | La consulta, la composición de filtros y la conversión de filas a objetos quedan juntas; la última conversión ocupa una línea extensa. Cambiar filtros es difícil de revisar. | Media |
| DT-08 | Esquema líneas 31–45; conexión línea 29 | SQLite no activa claves foráneas por defecto y la conexión no ejecuta `PRAGMA foreign_keys = ON`; las relaciones declaradas no protegen los datos en ejecución. | Alta |

## Calidad externa e interna

La versión inicial permite registrar, cambiar el estado, asignar una persona responsable, buscar solicitudes y obtener un conteo por estado. Para el usuario, esas operaciones pueden ser correctas en el camino habitual. La calidad interna es menor: validación, consultas y almacenamiento comparten una clase; la asignación puede guardar un responsable con área incorrecta o dejar una fila huérfana; y el motor no hace cumplir las relaciones declaradas.

La diferencia se hizo visible al probar el caso normal y los límites: una asignación en un área distinta de Alumnos conserva un área falsa; una asignación a un ID inexistente lanza un error después de insertar datos; y no había una prueba que abriera de nuevo la base para demostrar persistencia. La mejora separa los límites, conserva el contrato observable de las operaciones y agrega pruebas para esos casos.

## Priorización

Primero se corrigen DT-04, DT-05 y DT-08, porque afectan la consistencia. Luego se separan el servicio y el acceso a datos (DT-01 y DT-03). El objeto de parámetros y la extracción de la conversión reducen el costo de evolución (DT-02 y DT-07). La reutilización de estudiantes se limita a coincidencias exactas de email (DT-06); no se pretende implementar identidad institucional ni normalización avanzada.
