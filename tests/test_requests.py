import unittest

from requests_manager import Estado, Solicitudes


class SolicitudesTests(unittest.TestCase):
    def setUp(self):
        self.app = Solicitudes(":memory:")

    def tearDown(self):
        self.app.close()

    def registrar(self, descripcion="No puedo acceder al campus"):
        return self.app.registrar("Ana Pérez", "ana@example.test", "Alumnos", "Acceso", "Alta", descripcion)

    def test_registrar_y_listar_solicitud(self):
        solicitud_id = self.registrar()
        solicitudes = self.app.buscar()
        self.assertEqual(len(solicitudes), 1)
        self.assertEqual(solicitudes[0].id, solicitud_id)
        self.assertEqual(solicitudes[0].estado, Estado.PENDIENTE)
        self.assertEqual(solicitudes[0].estudiante, "Ana Pérez")

    def test_cambiar_estado(self):
        solicitud_id = self.registrar()
        self.app.cambiar_estado(solicitud_id, Estado.EN_REVISION)
        self.assertEqual(self.app.buscar()[0].estado, Estado.EN_REVISION)

    def test_asignar_responsable(self):
        solicitud_id = self.registrar()
        self.app.asignar_responsable(solicitud_id, "Luis Gómez")
        self.assertEqual(self.app.buscar()[0].responsable, "Luis Gómez")

    def test_buscar_filtra_por_estado_y_texto(self):
        self.registrar()
        self.registrar("Certificado analítico pendiente")
        resultados = self.app.buscar(estado=Estado.PENDIENTE, texto="certificado")
        self.assertEqual(len(resultados), 1)
        self.assertIn("Certificado", resultados[0].descripcion)

    def test_reporte_cuenta_por_estado(self):
        self.registrar()
        segunda = self.registrar("Otro trámite")
        self.app.cambiar_estado(segunda, Estado.RESUELTA)
        self.assertEqual(self.app.reporte(), {"Pendiente": 1, "En revisión": 0, "Resuelta": 1})

    def test_rechaza_datos_requeridos_vacios(self):
        with self.assertRaises(ValueError):
            self.app.registrar("Ana Pérez", "ana@example.test", "Alumnos", "Acceso", "Alta", "   ")


if __name__ == "__main__":
    unittest.main()
