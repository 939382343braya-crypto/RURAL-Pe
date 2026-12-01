import unittest
from datetime import date, timedelta
from dominio.validaciones import (
    validar_dni, validar_texto_persona, validar_comunidad, validar_hora,
    validar_edad, validar_cantidad
)
from aplicacion.centro_salud import CentroSalud
from aplicacion.reportes import generar_comparativa, generar_resumen_calidad
from dominio.modelos import Receta


class PruebasRuralP(unittest.TestCase):
    def setUp(self):
        self.centro = CentroSalud()

    def test_dni_solo_numeros(self):
        with self.assertRaises(ValueError):
            validar_dni("1234A678")

    def test_dni_ocho_digitos(self):
        with self.assertRaises(ValueError):
            validar_dni("12345")

    def test_rechaza_nombre_de_una_sola_letra_repetida(self):
        with self.assertRaises(ValueError):
            validar_texto_persona("AAAAA")

    def test_rechaza_zona_de_una_sola_letra_repetida(self):
        with self.assertRaises(ValueError):
            validar_comunidad("BBBBB")

    def test_registro_paciente(self):
        p = self.centro.registrar_paciente("12345678", "Ana Torres", "22", "Agopampa")
        self.assertEqual(p.nombre, "Ana Torres")

    def test_personal_y_herencia(self):
        self.assertEqual(len(self.centro.personal), 3)
        self.assertTrue(self.centro.personal[0].obtener_rol().startswith("Médico"))

    def test_registrar_personal_sin_credencial(self):
        persona = self.centro.registrar_personal(
            "40506070", "Luis Ramos", "EMP004", "Mañana", "Médico", "Medicina General")
        self.assertTrue(persona.obtener_rol().startswith("Médico"))

    def test_cita_atencion_y_receta(self):
        self.centro.registrar_paciente("12345678", "Ana Torres", "22", "Agopampa")
        fecha = (date.today() + timedelta(days=1)).isoformat()
        medico = self.centro.personal[0]
        self.centro.agendar_cita("12345678", medico, "Consulta", fecha, "08:00")
        self.centro.atender_cita("12345678")
        receta = self.centro.crear_receta("12345678", "Según indicación", "MED001", "2")
        self.assertTrue(receta.despachada)
        self.assertEqual(self.centro.almacen.buscar("MED001").stock, 98)

    def test_reporte(self):
        datos = self.centro.reporte_general()
        self.assertIn("pacientes", datos)
        self.assertEqual(datos["medicamentos"], 3)
        self.assertIn("citas_canceladas", datos)

    def test_reportes_usan_saltos_de_linea_reales(self):
        self.assertIn("\n", generar_comparativa())
        self.assertIn("\n", generar_resumen_calidad())

    def test_hora_rechaza_formato_invalido(self):
        with self.assertRaises(ValueError):
            validar_hora("8:00")

    def test_datos_numericos_rechazan_digitos_unicode(self):
        with self.assertRaises(ValueError):
            validar_dni("١٢٣٤٥٦٧٨")
        with self.assertRaises(ValueError):
            validar_edad("٢٢")
        with self.assertRaises(ValueError):
            validar_cantidad("٢")

    def test_receta_rechaza_medicamento_duplicado(self):
        cita = self._crear_cita_atendida()
        receta = Receta(cita, "Tomar después de comer")
        medicamento = self.centro.almacen.buscar("MED001")
        receta.agregar_item(medicamento, 1)
        with self.assertRaises(ValueError):
            receta.agregar_item(medicamento, 1)

    def test_cancelar_cita_pendiente(self):
        cita = self._crear_cita_atendida()
        cita.estado = "Pendiente"
        cita.paciente.estado = "Con cita"
        cancelada = self.centro.cancelar_cita(cita.paciente.dni)
        self.assertEqual(cancelada.estado, "Cancelada")
        self.assertEqual(cancelada.paciente.estado, "En espera")

    def test_historia_clinica_rechaza_nota_vacia(self):
        paciente = self.centro.registrar_paciente(
            "12345678", "Ana Torres", "22", "Agopampa")
        with self.assertRaises(ValueError):
            paciente.historia.agregar_nota("   ")

    def _crear_cita_atendida(self):
        paciente = self.centro.registrar_paciente(
            "12345678", "Ana Torres", "22", "Agopampa")
        fecha = (date.today() + timedelta(days=1)).isoformat()
        cita = self.centro.agendar_cita(
            "12345678", self.centro.personal[0], "Consulta", fecha, "08:00")
        cita.atender()
        return cita


if __name__ == "__main__":
    unittest.main()
