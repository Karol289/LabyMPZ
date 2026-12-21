import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.funckja_D import scan_label_code


def test_valid_ean13_scan():
    """Poprawny 13-cyfrowy kod EAN-13 powinien zostać rozpoznany jako EAN-13."""
    result = scan_label_code("5901234123457")
    assert result["valid"] is True
    assert result["type"] == "EAN-13"
    assert result["code"] == "5901234123457"
    assert result["error"] is None


def test_valid_qr_scan():
    """Poprawny kod QR z prefiksem PKG: powinien zostać rozpoznany jako QR."""
    result = scan_label_code("PKG:PL-2026-0001")
    assert result["valid"] is True
    assert result["type"] == "QR"
    assert result["code"] == "PKG:PL-2026-0001"
    assert result["error"] is None


def test_invalid_ean13_checksum():
    """Kod EAN-13 z błędną cyfrą kontrolną powinien zostać odrzucony."""
    result = scan_label_code("5901234123458")
    assert result["valid"] is False
    assert result["type"] is None
    assert result["code"] is None
    assert result["error"] is not None


def test_invalid_qr_empty_identifier():
    """Kod QR bez identyfikatora po prefiksie PKG: powinien zostać odrzucony."""
    result = scan_label_code("PKG:")
    assert result["valid"] is False
    assert result["type"] is None
    assert result["error"] is not None


def test_unknown_code_format():
    """Kod niepasujący ani do EAN-13, ani do QR powinien zostać odrzucony."""
    result = scan_label_code("INVALID-CODE-123")
    assert result["valid"] is False
    assert result["type"] is None
    assert result["error"] is not None


def test_empty_scan_input():
    """Pusty odczyt ze skanera powinien zostać odrzucony z komunikatem błędu."""
    result = scan_label_code("")
    assert result["valid"] is False
    assert result["type"] is None
    assert result["error"] is not None