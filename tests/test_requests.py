import unittest
import tempfile
from pathlib import Path

from requests_manager import Estado, SolicitudNueva, Solicitudes
from requests_manager.repository import SQLiteSolicitudRepository


class SolicitudesTests(unittest.TestCase):
    def setUp(self):
        self.app = Solicitudes(":memory:")

    def tearDown(self):
        self.app.close()

    def nueva(self, descripcion="No puedo acceder al campus", area="Alumnos"):
        return SolicitudNueva(
            estudiante="Ana Pérez",
            email="ana@example.test",
            area=area,
            tipo="Acceso",
            prioridad="Alta",
            descripcion=descripcion,
        )

    def test_registrar_y_listar_solicitud(self):
        solicitud_id = self.app.registrar(self.nueva())
        solicitudes = self.app.buscar()
        self.assertEqual(len(solicitudes), 1)
        self.assertEqual(solicitudes[0].id, solicitud_id)
        self.assertEqual(solicitudes[0].estado, Estado.PENDIENTE)
        self.assertEqual(solicitudes[0].estudiante, "Ana Pérez")

    def test_cambiar_estado(self):
        solicitud_id = self.app.registrar(self.nueva())
        self.app.cambiar_estado(solicitud_id, Estado.EN_REVISION)
        self.assertEqual(self.app.buscar()[0].estado, Estado.EN_REVISION)

    def test_asignar_responsable_conserva_area_de_solicitud(self):
        solicitud_id = self.app.registrar(self.nueva(area="Biblioteca"))
        self.app.asignar_responsable(solicitud_id, "Luis Gómez")
        solicitud = self.app.buscar()[0]
        self.assertEqual(solicitud.responsable, "Luis Gómez")
        self.assertEqual(solicitud.responsable_area, "Biblioteca")

    def test_asignar_a_solicitud_inexistente_falla_sin_cambiar_datos(self):
        with self.assertRaises(ValueError):
            self.app.asignar_responsable(999, "Luis Gómez")
        self.assertEqual(self.app.buscar(), [])

    def test_asignacion_invalida_no_deja_responsable_huerfano(self):
        repo = SQLiteSolicitudRepository(":memory:")
        app = Solicitudes(repository=repo)
        with self.assertRaises(ValueError):
            app.asignar_responsable(999, "Luis Gómez")
        total = repo._db.execute("SELECT COUNT(*) FROM responsables").fetchone()[0]
        self.assertEqual(total, 0)
        app.close()

    def test_buscar_filtra_por_estado_y_texto(self):
        self.app.registrar(self.nueva())
        self.app.registrar(self.nueva("Certificado analítico pendiente"))
        resultados = self.app.buscar(estado=Estado.PENDIENTE, texto="certificado")
        self.assertEqual(len(resultados), 1)
        self.assertIn("Certificado", resultados[0].descripcion)

    def test_reporte_cuenta_por_estado(self):
        self.app.registrar(self.nueva())
        segunda = self.app.registrar(self.nueva("Otro trámite"))
        self.app.cambiar_estado(segunda, Estado.RESUELTA)
        self.assertEqual(self.app.reporte(), {"Pendiente": 1, "En revisión": 0, "Resuelta": 1})

    def test_rechaza_datos_requeridos_vacios(self):
        with self.assertRaises(ValueError):
            self.app.registrar(self.nueva("   "))

    def test_persistencia_entre_aperturas(self):
        with tempfile.TemporaryDirectory() as directorio:
            ruta = Path(directorio) / "solicitudes.db"
            app = Solicitudes(str(ruta))
            app.registrar(self.nueva())
            app.close()
            app = Solicitudes(str(ruta))
            self.assertEqual(len(app.buscar()), 1)
            app.close()

    def test_rechaza_estado_que_no_pertenece_al_catalogo(self):
        solicitud_id = self.app.registrar(self.nueva())
        with self.assertRaises(ValueError):
            self.app.cambiar_estado(solicitud_id, "Cerrada")

    def test_cambiar_estado_de_solicitud_inexistente_falla(self):
        with self.assertRaises(ValueError):
            self.app.cambiar_estado(999, Estado.RESUELTA)


if __name__ == "__main__":
    unittest.main()
