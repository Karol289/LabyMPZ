import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.funckja_D import scan_label_code


class TestScanLabelCode(unittest.TestCase):
    def test_valid_ean13_scan(self):
        """Poprawny 13-cyfrowy kod EAN-13 powinien zostać rozpoznany jako EAN-13."""
        result = scan_label_code("5901234123457")
        self.assertTrue(result["valid"])
        self.assertEqual(result["type"], "EAN-13")
        self.assertEqual(result["code"], "5901234123457")
        self.assertIsNone(result["error"])

    def test_valid_qr_scan(self):
        """Poprawny kod QR z prefiksem PKG: powinien zostać rozpoznany jako QR."""
        result = scan_label_code("PKG:PL-2026-0001")
        self.assertTrue(result["valid"])
        self.assertEqual(result["type"], "QR")
        self.assertEqual(result["code"], "PKG:PL-2026-0001")
        self.assertIsNone(result["error"])

    def test_invalid_ean13_checksum(self):
        """Kod EAN-13 z błędną cyfrą kontrolną powinien zostać odrzucony."""
        result = scan_label_code("5901234123458")
        self.assertFalse(result["valid"])
        self.assertIsNone(result["type"])
        self.assertIsNone(result["code"])
        self.assertIsNotNone(result["error"])

    def test_invalid_qr_empty_identifier(self):
        """Kod QR bez identyfikatora po prefiksie PKG: powinien zostać odrzucony."""
        result = scan_label_code("PKG:")
        self.assertFalse(result["valid"])
        self.assertIsNone(result["type"])
        self.assertIsNotNone(result["error"])

    def test_unknown_code_format(self):
        """Kod niepasujący ani do EAN-13, ani do QR powinien zostać odrzucony."""
        result = scan_label_code("INVALID-CODE-123")
        self.assertFalse(result["valid"])
        self.assertIsNone(result["type"])
        self.assertIsNotNone(result["error"])

    def test_empty_scan_input(self):
        """Pusty odczyt ze skanera powinien zostać odrzucony z komunikatem błędu."""
        result = scan_label_code("")
        self.assertFalse(result["valid"])
        self.assertIsNone(result["type"])
        self.assertIsNotNone(result["error"])


if __name__ == "__main__":
    unittest.main()
