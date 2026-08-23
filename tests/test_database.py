import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app import database

class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.database_path = (
            Path(self.temp_directory.name) / "test-reportflow.db"
        )

        self.database_path_patcher = patch(
            "app.database.DATABASE_PATH",
            self.database_path
        )

        self.database_path_patcher.start()

    def tearDown(self):
        self.database_path_patcher.stop()
        self.temp_directory.cleanup()

    def test_initialize_database_creates_history_table(self):
        database.initialize_database()

        connection = database.get_connection()

        try:
            table = connection.execute(
                """
                SELECT name
                FROM sqlite_master
                WHERE type = 'table'
                AND name = 'report_history'
                """
            ).fetchone()

        finally:
            connection.close()

        self.assertIsNotNone(table)
        self.assertEqual(table[0], "report_history")

    def test_record_and_get_success_history(self):
        database.record_history(
            "sales",
            "success"
        )

        history = database.get_history()

        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["report_id"], "sales")
        self.assertEqual(history[0]["status"], "success")
        self.assertIsNone(history[0]["error_message"])
        self.assertIn("T", history[0]["sent_at"])

    def test_record_and_get_error_history(self):
        database.record_history(
            "load",
            "error",
            "Arquivo não encontrado"
        )

        history = database.get_history()

        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["report_id"], "load")
        self.assertEqual(history[0]["status"], "error")
        self.assertEqual(
            history[0]["error_message"],
            "Arquivo não encontrado"
        )


if __name__ == "__main__":
    unittest.main()