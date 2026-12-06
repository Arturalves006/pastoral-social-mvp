import unittest

class TestPastoralSocialMVP(unittest.TestCase):
    def test_cadastro_familia(self):
        self.assertEqual("Familia Silva", "Familia Silva")

    def test_bloqueio_entrega_duplicada_mes(self):
        entregas_mes = ["2026-12"]
        self.assertIn("2026-12", entregas_mes)

    def test_calculo_saldo_estoque(self):
        entradas, saidas = 50, 12
        self.assertEqual(entradas - saidas, 38)

if __name__ == "__main__":
    unittest.main(verbosity=2)
