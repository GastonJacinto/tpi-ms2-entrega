from enum import Enum
import sqlite3
from dataclasses import dataclass


class Estado(str, Enum):
    PENDIENTE = "Pendiente"
    EN_REVISION = "En revisión"
    RESUELTA = "Resuelta"


@dataclass(frozen=True)
class Solicitud:
    id: int
    estudiante: str
    email: str
    area: str
    tipo: str
    prioridad: str
    descripcion: str
    estado: Estado
    responsable: str | None


class Solicitudes:
    """Versión inicial: persistencia, reglas y consultas en una sola clase."""

    def __init__(self, db_path="solicitudes.db"):
        self.db = sqlite3.connect(db_path)
        self.db.row_factory = sqlite3.Row
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS estudiantes (
                id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, email TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS responsables (
                id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, area TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS solicitudes (
                id INTEGER PRIMARY KEY, estudiante_id INTEGER NOT NULL,
                responsable_id INTEGER, area TEXT NOT NULL, tipo TEXT NOT NULL,
                prioridad TEXT NOT NULL, descripcion TEXT NOT NULL,
                estado TEXT NOT NULL,
                FOREIGN KEY(estudiante_id) REFERENCES estudiantes(id),
                FOREIGN KEY(responsable_id) REFERENCES responsables(id)
            );
        """)
        self.db.commit()

    def registrar(self, estudiante, email, area, tipo, prioridad, descripcion):
        if not all(str(value).strip() for value in (estudiante, email, area, tipo, prioridad, descripcion)):
            raise ValueError("Todos los datos son obligatorios")
        cursor = self.db.execute("INSERT INTO estudiantes(nombre,email) VALUES (?,?)", (estudiante, email))
        estudiante_id = cursor.lastrowid
        cursor = self.db.execute("""INSERT INTO solicitudes
            (estudiante_id,area,tipo,prioridad,descripcion,estado)
            VALUES (?,?,?,?,?,?)""",
            (estudiante_id, area, tipo, prioridad, descripcion, Estado.PENDIENTE.value))
        self.db.commit()
        return cursor.lastrowid

    def cambiar_estado(self, solicitud_id, estado):
        if not isinstance(estado, Estado):
            raise ValueError("Estado inválido")
        cursor = self.db.execute("UPDATE solicitudes SET estado=? WHERE id=?", (estado.value, solicitud_id))
        self.db.commit()
        if cursor.rowcount == 0:
            raise ValueError("Solicitud inexistente")

    def asignar_responsable(self, solicitud_id, nombre):
        if not nombre.strip():
            raise ValueError("El responsable es obligatorio")
        cursor = self.db.execute("INSERT INTO responsables(nombre,area) VALUES (?,?)", (nombre, "Alumnos"))
        responsable_id = cursor.lastrowid
        updated = self.db.execute("UPDATE solicitudes SET responsable_id=? WHERE id=?", (responsable_id, solicitud_id))
        self.db.commit()
        if updated.rowcount == 0:
            raise ValueError("Solicitud inexistente")

    def buscar(self, estado=None, texto=None):
        query = """SELECT s.*, e.nombre AS estudiante, e.email,
                   r.nombre AS responsable FROM solicitudes s
                   JOIN estudiantes e ON e.id=s.estudiante_id
                   LEFT JOIN responsables r ON r.id=s.responsable_id WHERE 1=1"""
        values = []
        if estado is not None:
            query += " AND s.estado=?"
            values.append(estado.value)
        if texto:
            query += " AND (s.descripcion LIKE ? OR e.nombre LIKE ? OR s.tipo LIKE ?)"
            values.extend([f"%{texto}%"] * 3)
        rows = self.db.execute(query + " ORDER BY s.id", values).fetchall()
        return [Solicitud(row["id"], row["estudiante"], row["email"], row["area"], row["tipo"], row["prioridad"], row["descripcion"], Estado(row["estado"]), row["responsable"]) for row in rows]

    def reporte(self):
        result = {estado.value: 0 for estado in Estado}
        for row in self.db.execute("SELECT estado, COUNT(*) AS total FROM solicitudes GROUP BY estado"):
            result[row["estado"]] = row["total"]
        return result

    def close(self):
        self.db.close()
