
import csv
import os
import tempfile
import unittest

from logger import HoneypotLogger


class TestHoneypotLogger(unittest.TestCase):

    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".csv"
        )
        self.temp_file.close()

        self.logger = HoneypotLogger(self.temp_file.name)

    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.remove(self.temp_file.name)

    def test_csv_file_created(self):
        self.assertTrue(os.path.exists(self.temp_file.name))

    def test_csv_headers(self):
        with open(self.temp_file.name, newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            headers = next(reader)

        self.assertEqual(
            headers,
            ["Timestamp", "IP Address", "Port", "Status"]
        )

    def test_connection_logged(self):
        self.logger.log_connection(
            "127.0.0.1",
            2222,
            "TEST"
        )

        with open(self.temp_file.name, newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["IP Address"], "127.0.0.1")
        self.assertEqual(rows[0]["Port"], "2222")
        self.assertEqual(rows[0]["Status"], "TEST")


if __name__ == "__main__":
    unittest.main(verbosity=2)
