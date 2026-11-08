from dataclasses import dataclass
from enum import Enum


class Estado(str, Enum):
    PENDIENTE = "Pendiente"
    EN_REVISION = "En revisión"
    RESUELTA = "Resuelta"


@dataclass(frozen=True)
class SolicitudNueva:
    estudiante: str
    email: str
    area: str
    tipo: str
    prioridad: str
    descripcion: str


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
    responsable: str | None = None
    responsable_area: str | None = None
