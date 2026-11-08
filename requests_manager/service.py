from .models import Estado, Solicitud, SolicitudNueva
from .repository import SQLiteSolicitudRepository, SolicitudRepository


class Solicitudes:
    def __init__(self, db_path: str = "solicitudes.db", repository: SolicitudRepository | None = None):
        self._repository = repository if repository is not None else SQLiteSolicitudRepository(db_path)

    def registrar(self, solicitud: SolicitudNueva) -> int:
        self._validar(solicitud)
        return self._repository.registrar(solicitud)

    def cambiar_estado(self, solicitud_id: int, estado: Estado) -> None:
        if not isinstance(estado, Estado):
            raise ValueError("Estado inválido")
        self._repository.cambiar_estado(solicitud_id, estado)

    def asignar_responsable(self, solicitud_id: int, nombre: str) -> None:
        if not nombre.strip():
            raise ValueError("El responsable es obligatorio")
        self._repository.asignar_responsable(solicitud_id, nombre.strip())

    def buscar(self, estado: Estado | None = None, texto: str | None = None) -> list[Solicitud]:
        return self._repository.buscar(estado, texto.strip() if texto else None)

    def reporte(self) -> dict[str, int]:
        return self._repository.reporte()

    def close(self) -> None:
        self._repository.close()

    @staticmethod
    def _validar(solicitud: SolicitudNueva) -> None:
        if not isinstance(solicitud, SolicitudNueva):
            raise ValueError("Formato de solicitud inválido")
        if not all(value.strip() for value in (
            solicitud.estudiante, solicitud.email, solicitud.area,
            solicitud.tipo, solicitud.prioridad, solicitud.descripcion,
        )):
            raise ValueError("Todos los datos son obligatorios")
