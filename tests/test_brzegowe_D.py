import pytest
from funckja_D import scan_label_code


@pytest.fixture
def test_valid_ean13():
    result = scan_label_code("5901234123457")

    assert result["valid"] is True
    assert result["type"] == "EAN-13"
    assert result["code"] == "5901234123457"
    assert result["error"] is None


# TESTY BRZEGOWE - PUSTE DANE

def test_empty_string():
    result = scan_label_code("")

    assert result["valid"] is False
    assert result["error"] == "The code is empty."


def test_only_spaces():
    result = scan_label_code("     ")

    assert result["valid"] is False
    assert result["error"] == "The code is empty."


def test_spaces_around_valid_ean13():
    result = scan_label_code(" 5901234123457 ")

    assert result["valid"] is True
    assert result["code"] == "5901234123457"


# TESTY BRZEGOWE - DŁUGOŚĆ EAN-13

@pytest.mark.parametrize("code", [
    "590123412345",       # 12 cyfr
    "59012341234578",     # 14 cyfr
    "5",                  # 1 cyfra
    "123456789012",       # 12 cyfr
])

def test_invalid_ean13_length(code):
    result = scan_label_code(code)

    assert result["valid"] is False
    assert result["error"] == "EAN-13 code must have 13 digits."


# TESTY BRZEGOWE - CYFRA KONTROLNA

def test_incorrect_ean13_checksum():
    result = scan_label_code("5901234123456")

    assert result["valid"] is False
    assert result["error"] == "Incorrect EAN-13 checksum."


# TESTY - NIEPOPRAWNE ZNAKI

@pytest.mark.parametrize("code", [
    "59012341234AB",
    "590123412345!",
    "ABCDEFGHIJKLM",
    "59012341234 7",
])

def test_invalid_characters(code):
    result = scan_label_code(code)

    assert result["valid"] is False
    assert result["error"] == "Etiquette format not recognized."


# TESTY - NIEPOPRAWNY TYP DANYCH

@pytest.mark.parametrize("value", [
    None,
    1234567890123,
    123.45,
    True,
    [],
    {},
])

def test_input_not_string(value):
    result = scan_label_code(value)

    assert result["valid"] is False
    assert result["error"] == "Input must be a string"
