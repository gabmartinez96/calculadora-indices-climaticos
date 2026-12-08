import csv
import unittest

from indices_climaticos import calcular_indices


class CalcularIndicesTest(unittest.TestCase):
    def test_calcula_indices_e_ordena_observacoes(self):
        observacoes = [
            {"data": "2024-01-03", "precipitacao_mm": "2", "tmin_c": "8", "tmax_c": "18"},
            {"data": "2024-01-01", "precipitacao_mm": "0", "tmin_c": "10", "tmax_c": "20"},
            {"data": "2024-01-02", "precipitacao_mm": "1", "tmin_c": "7", "tmax_c": "15"},
        ]

        indices = calcular_indices(observacoes)

        self.assertEqual(indices["PRCPTOT (mm)"], 3)
        self.assertEqual(indices["RX1day (mm)"], 2)
        self.assertEqual(indices["CDD (dias)"], 1)
        self.assertEqual(indices["CWD (dias)"], 2)
        self.assertEqual(indices["TXx (°C)"], 20)
        self.assertEqual(indices["TNn (°C)"], 7)
        self.assertAlmostEqual(indices["DTR (°C)"], 28 / 3)
        self.assertEqual(indices["Dias chuvosos (dias)"], 2)

    def test_intervalo_sem_observacao_interrompe_sequencias(self):
        observacoes = [
            {"data": "2024-01-01", "precipitacao_mm": "0", "tmin_c": "1", "tmax_c": "2"},
            {"data": "2024-01-03", "precipitacao_mm": "0", "tmin_c": "1", "tmax_c": "2"},
        ]

        indices = calcular_indices(observacoes)

        self.assertEqual(indices["CDD (dias)"], 1)

    def test_rejeita_temperaturas_incoerentes(self):
        observacoes = [
            {"data": "2024-01-01", "precipitacao_mm": "0", "tmin_c": "5", "tmax_c": "4"}
        ]

        with self.assertRaisesRegex(ValueError, "Tmin não pode ser maior"):
            calcular_indices(observacoes)

    def test_rejeita_campos_extras(self):
        observacoes = csv.DictReader(
            [
                "data,precipitacao_mm,tmin_c,tmax_c",
                "2024-01-01,0,1,2,campo extra",
            ]
        )

        with self.assertRaisesRegex(ValueError, "Número de campos inválido"):
            calcular_indices(observacoes)

    def test_rejeita_arquivo_sem_observacoes(self):
        with self.assertRaisesRegex(ValueError, "não contém observações"):
            calcular_indices([])


if __name__ == "__main__":
    unittest.main()
