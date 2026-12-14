"""Tests for Dashboard Saúde & Finanças.

AI assistance citation: an AI assistant (Muse) helped write these automated
tests for Maria Sambé's existing CS50 final project.
"""

from datetime import date
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest

# Point the module-level app at a throwaway database before importing it.
_TEST_DIR = tempfile.mkdtemp(prefix="cs50-dashboard-tests-")
os.environ["DATABASE_PATH"] = str(Path(_TEST_DIR) / "module-test.db")
os.environ["SECRET_KEY"] = "test-secret"

from app import calcular_imc, classificar_imc, create_app  # noqa: E402


class DashboardTestCase(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = Path(self.temp_dir.name) / "test-dashboard.db"
        self.app = create_app(self.database)
        self.app.config.update(TESTING=True)
        self.client = self.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def query_one(self, sql, parameters=()):
        conn = sqlite3.connect(self.database)
        conn.row_factory = sqlite3.Row
        try:
            return conn.execute(sql, parameters).fetchone()
        finally:
            conn.close()

    def test_imc_calculation_and_classification_boundaries(self):
        self.assertEqual(calcular_imc(65, 1.65), 23.88)
        self.assertEqual(calcular_imc(70, 0), 0)
        self.assertEqual(classificar_imc(18.49)[0], "Abaixo do peso")
        self.assertEqual(classificar_imc(18.5)[0], "Peso normal")
        self.assertEqual(classificar_imc(25)[0], "Excesso de peso")
        self.assertEqual(classificar_imc(30)[0], "Obesidade")

    def test_empty_database_is_seeded_once_with_demo_data(self):
        response = self.client.get("/dashboard")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Maria (demonstração)".encode(), response.data)
        self.assertIn(b"8500", response.data)
        self.assertIn("1250.50".encode(), response.data)

        self.client.get("/dashboard")
        count = self.query_one("SELECT COUNT(*) AS total FROM usuarios")["total"]
        self.assertEqual(count, 1)

    def test_profile_and_steps_are_saved_and_shown_on_dashboard(self):
        self.client.get("/dashboard")  # create demo profile

        response = self.client.post(
            "/saude",
            data={
                "action": "perfil",
                "nome": "Maria Teste",
                "peso": "70",
                "altura": "1.75",
                "meta_passos": "12000",
            },
            follow_redirects=True,
        )
        self.assertIn("Perfil de saúde guardado".encode(), response.data)

        response = self.client.post(
            "/saude",
            data={
                "action": "passos",
                "data": date.today().isoformat(),
                "passos": "6000",
            },
            follow_redirects=True,
        )
        self.assertIn("Registo de passos guardado".encode(), response.data)

        dashboard = self.client.get("/dashboard")
        self.assertIn(b"Maria Teste", dashboard.data)
        self.assertIn(b"22.86", dashboard.data)
        self.assertIn(b"6000", dashboard.data)
        self.assertIn(b"50% da meta (12000)", dashboard.data)

    def test_steps_for_same_date_are_updated_not_duplicated(self):
        self.client.get("/dashboard")
        today = date.today().isoformat()
        for steps in ("1000", "2500"):
            self.client.post(
                "/saude",
                data={"action": "passos", "data": today, "passos": steps},
            )

        row = self.query_one(
            """
            SELECT COUNT(*) AS total, MAX(passos) AS passos
            FROM registos_saude WHERE data = ?
            """,
            (today,),
        )
        self.assertEqual(row["total"], 1)
        self.assertEqual(row["passos"], 2500)

    def test_income_and_expense_change_dashboard_totals(self):
        self.client.get("/dashboard")
        today = date.today().isoformat()

        response = self.client.post(
            "/financas",
            data={
                "data": today,
                "descricao": "Trabalho extra",
                "valor": "100.25",
                "tipo": "receita",
            },
            follow_redirects=True,
        )
        self.assertIn("Transação guardada".encode(), response.data)

        self.client.post(
            "/financas",
            data={
                "data": today,
                "descricao": "Livro",
                "valor": "20.25",
                "tipo": "despesa",
            },
        )

        dashboard = self.client.get("/dashboard")
        self.assertIn(b"Trabalho extra", dashboard.data)
        self.assertIn(b"Livro", dashboard.data)
        self.assertIn(b"1330.50", dashboard.data)  # 1250.50 + 100.25 - 20.25

    def test_invalid_health_and_finance_data_are_rejected(self):
        self.client.get("/dashboard")
        before = self.query_one("SELECT COUNT(*) AS total FROM financas")["total"]

        response = self.client.post(
            "/saude",
            data={
                "action": "perfil",
                "nome": "Maria Teste",
                "peso": "10",
                "altura": "1.75",
                "meta_passos": "10000",
            },
            follow_redirects=True,
        )
        self.assertIn("O peso deve estar".encode(), response.data)

        response = self.client.post(
            "/financas",
            data={
                "data": date.today().isoformat(),
                "descricao": "Valor inválido",
                "valor": "-5",
                "tipo": "despesa",
            },
            follow_redirects=True,
        )
        self.assertIn("O valor deve ser maior".encode(), response.data)
        after = self.query_one("SELECT COUNT(*) AS total FROM financas")["total"]
        self.assertEqual(after, before)

    def test_main_pages_load(self):
        for path in ("/", "/dashboard", "/saude", "/financas", "/sobre"):
            with self.subTest(path=path):
                response = self.client.get(path, follow_redirects=True)
                self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
