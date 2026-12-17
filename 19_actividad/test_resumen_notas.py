import unittest
# from resumen_notas_base import resumir_por_curso
from resumen_notas_optimizado import resumir_por_curso


class TestResumenNotas(unittest.TestCase):

    def test_resumir_por_curso(self):
        registros = [
            ("Curso 01", 8.0),
            ("Curso 01", 10.0),
            ("Curso 02", 6.0),
            ("Curso 02", 8.0)
        ]

        esperado = {
            "Curso 01": (2, 9.0),
            "Curso 02": (2, 7.0)
        }

        resultado = resumir_por_curso(registros)

        self.assertEqual(resultado, esperado)


if __name__ == "__main__":
    unittest.main()
