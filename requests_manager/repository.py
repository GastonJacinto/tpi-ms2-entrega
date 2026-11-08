import sqlite3
from typing import Protocol

from .models import Estado, Solicitud, SolicitudNueva


class SolicitudRepository(Protocol):
    def registrar(self, solicitud: SolicitudNueva) -> int: ...
    def cambiar_estado(self, solicitud_id: int, estado: Estado) -> None: ...
    def asignar_responsable(self, solicitud_id: int, nombre: str) -> None: ...
    def buscar(self, estado: Estado | None = None, texto: str | None = None) -> list[Solicitud]: ...
    def reporte(self) -> dict[str, int]: ...
    def close(self) -> None: ...


class SQLiteSolicitudRepository:
    def __init__(self, db_path: str = "solicitudes.db"):
        self._db = sqlite3.connect(db_path)
        self._db.row_factory = sqlite3.Row
        self._db.execute("PRAGMA foreign_keys = ON")
        self._db.executescript("""
            CREATE TABLE IF NOT EXISTS estudiantes (
                id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, email TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS responsables (
                id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, area TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS solicitudes (
                id INTEGER PRIMARY KEY, estudiante_id INTEGER NOT NULL,
                responsable_id INTEGER, area TEXT NOT NULL, tipo TEXT NOT NULL,
                prioridad TEXT NOT NULL, descripcion TEXT NOT NULL, estado TEXT NOT NULL,
                FOREIGN KEY(estudiante_id) REFERENCES estudiantes(id),
                FOREIGN KEY(responsable_id) REFERENCES responsables(id)
            );
        """)
        self._db.commit()

    def registrar(self, solicitud: SolicitudNueva) -> int:
        with self._db:
            estudiante = self._db.execute("SELECT id FROM estudiantes WHERE email=?", (solicitud.email,)).fetchone()
            if estudiante is None:
                cursor = self._db.execute("INSERT INTO estudiantes(nombre,email) VALUES (?,?)",
                                          (solicitud.estudiante, solicitud.email))
                estudiante_id = cursor.lastrowid
            else:
                estudiante_id = estudiante["id"]
                self._db.execute("UPDATE estudiantes SET nombre=? WHERE id=?",
                                 (solicitud.estudiante, estudiante_id))
            cursor = self._db.execute("""INSERT INTO solicitudes
                (estudiante_id,area,tipo,prioridad,descripcion,estado)
                VALUES (?,?,?,?,?,?)""",
                (estudiante_id, solicitud.area, solicitud.tipo, solicitud.prioridad,
                 solicitud.descripcion, Estado.PENDIENTE.value))
            return cursor.lastrowid

    def cambiar_estado(self, solicitud_id: int, estado: Estado) -> None:
        with self._db:
            cursor = self._db.execute("UPDATE solicitudes SET estado=? WHERE id=?", (estado.value, solicitud_id))
            self._exigir_existente(cursor.rowcount)

    def asignar_responsable(self, solicitud_id: int, nombre: str) -> None:
        with self._db:
            solicitud = self._db.execute("SELECT area FROM solicitudes WHERE id=?", (solicitud_id,)).fetchone()
            if solicitud is None:
                raise ValueError("Solicitud inexistente")
            cursor = self._db.execute("INSERT INTO responsables(nombre,area) VALUES (?,?)", (nombre, solicitud["area"]))
            self._db.execute("UPDATE solicitudes SET responsable_id=? WHERE id=?", (cursor.lastrowid, solicitud_id))

    def buscar(self, estado: Estado | None = None, texto: str | None = None) -> list[Solicitud]:
        query = """SELECT s.*, e.nombre AS estudiante, e.email, r.nombre AS responsable,
                   r.area AS responsable_area FROM solicitudes s
                   JOIN estudiantes e ON e.id=s.estudiante_id
                   LEFT JOIN responsables r ON r.id=s.responsable_id WHERE 1=1"""
        values: list[str] = []
        if estado is not None:
            query += " AND s.estado=?"
            values.append(estado.value)
        if texto:
            query += " AND (s.descripcion LIKE ? OR e.nombre LIKE ? OR s.tipo LIKE ?)"
            values.extend([f"%{texto}%"] * 3)
        rows = self._db.execute(query + " ORDER BY s.id", values).fetchall()
        return [self._map_solicitud(row) for row in rows]

    def reporte(self) -> dict[str, int]:
        result = {estado.value: 0 for estado in Estado}
        rows = self._db.execute("SELECT estado, COUNT(*) AS total FROM solicitudes GROUP BY estado")
        result.update({row["estado"]: row["total"] for row in rows})
        return result

    @staticmethod
    def _map_solicitud(row: sqlite3.Row) -> Solicitud:
        return Solicitud(
            id=row["id"], estudiante=row["estudiante"], email=row["email"],
            area=row["area"], tipo=row["tipo"], prioridad=row["prioridad"],
            descripcion=row["descripcion"], estado=Estado(row["estado"]),
            responsable=row["responsable"], responsable_area=row["responsable_area"],
        )

    @staticmethod
    def _exigir_existente(filas: int) -> None:
        if filas == 0:
            raise ValueError("Solicitud inexistente")

    def close(self) -> None:
        self._db.close()
