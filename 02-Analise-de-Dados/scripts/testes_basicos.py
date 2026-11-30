"""Testes automatizados simples para validar ETL e integridade dos CSVs."""
import csv
import subprocess
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = PROJECT_ROOT / "02-Analise-de-Dados" / "scripts"
DATA = PROJECT_ROOT / "02-Analise-de-Dados" / "dados"


class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable, str(SCRIPTS / "etl.py")], check=True, cwd=PROJECT_ROOT)
        with (DATA / "estoque_tratado.csv").open(encoding="utf-8", newline="") as file:
            cls.rows = list(csv.DictReader(file))

    def test_ten_products_in_output(self):
        self.assertEqual(len(self.rows), 10)

    def test_unique_product_ids(self):
        ids = [r["produto_id"] for r in self.rows]
        self.assertEqual(len(ids), len(set(ids)))

    def test_non_negative_stock_and_demand(self):
        for row in self.rows:
            self.assertGreaterEqual(int(row["estoque_atual"]), 0)
            self.assertGreaterEqual(int(row["demanda_mensal"]), 0)

    def test_sales_and_coverage_are_valid(self):
        for row in self.rows:
            self.assertGreaterEqual(int(row["vendas_periodo"]), 0)
            if row["cobertura_meses"]:
                self.assertGreaterEqual(float(row["cobertura_meses"]), 0)

    def test_expected_critical_stock_items_exist(self):
        critical = [r["produto_id"] for r in self.rows if int(r["estoque_atual"]) < int(r["demanda_mensal"])]
        self.assertEqual(set(critical), {"P002", "P004", "P007", "P008"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
