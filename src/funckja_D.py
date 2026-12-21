"""
Zadanie #72: Integracja modułu skanera QR/EAN.
User Story #23: Możliwość skanowania etykiet paczki.

Wybrane kryterium akceptacji (US #23):
- 1. Integracja modułu skanera QR/EAN.

Założenia funkcji `scan_label_code(raw_input: str) -> dict`:
1. Przyjmuje `raw_input` (str) — surowy ciąg znaków odczytany przez skaner QR/EAN.
2. Rozpoznaje i waliduje dwa formaty etykiet:
   - **EAN-13**: dokładnie 13 cyfr (0-9) z poprawną cyfrą kontrolną EAN-13:
     * suma cyfr na pozycjach nieparzystych (indeksy 0, 2, 4, 6, 8, 10) * 1
     * + suma cyfr na pozycjach parzystych (indeksy 1, 3, 5, 7, 9, 11) * 3
     * cyfra_kontrolna = (10 - (suma % 10)) % 10
   - **QR**: ciąg zaczynający się od prefiksu `"PKG:"`, po którym znajduje się
     niepusty identyfikator paczki (co najmniej 3 znaki alfanumeryczne/myślniki, bez spacji).
3. Zwraca słownik o kluczach:
   - `"valid"` (bool): True, jeśli kod jest poprawny; False w przeciwnym razie.
   - `"type"` (str | None): `"EAN-13"` lub `"QR"` dla poprawnego kodu; `None` przy błędzie.
   - `"code"` (str | None): oczyszczony kod etykiety dla poprawnego kodu; `None` przy błędzie.
   - `"error"` (str | None): `None` dla poprawnego kodu; niepusty opis błędu przy niepowodzeniu.
"""


import re

_QR_PREFIX = "PKG:"
_QR_ID_PATTERN = re.compile(r"^[A-Za-z0-9-]{3,}$")


def _ean13_checksum_ok(digits: str) -> bool:
    """Sprawdza cyfrę kontrolną EAN-13."""
    first_12 = [int(d) for d in digits[:12]]

    odd_positions_sum = sum(first_12[0::2])
    even_positions_sum = sum(first_12[1::2])

    total = odd_positions_sum * 1 + even_positions_sum * 3
    expected_check_digit = (10 - (total % 10)) % 10

    return expected_check_digit == int(digits[12])


def _error(message: str) -> dict:
    return {"valid": False, "type": None, "code": None, "error": message}


def scan_label_code(raw_input: str) -> dict:
    """Przetwarza i weryfikuje kod etykiety odczytany ze skanera QR/EAN."""
    if not isinstance(raw_input, str):
        return _error("Input must be a string")

    code = raw_input.strip()
    if not code:
        return _error("The code is empty.")

    if code.startswith(_QR_PREFIX):
        package_id = code[len(_QR_PREFIX):]
        if not _QR_ID_PATTERN.match(package_id):
            return _error("Niepoprawny identyfikator paczki w kodzie QR.")
        return {"valid": True, "type": "QR", "code": code, "error": None}

    if code.isdigit() and code.isascii():
        if len(code) != 13:
            return _error("EAN-13 code must have 13 digits.")
        if not _ean13_checksum_ok(code):
            return _error("Incorrect EAN-13 checksum.")
        return {"valid": True, "type": "EAN-13", "code": code, "error": None}

    return _error("Etiquette format not recognized.")
