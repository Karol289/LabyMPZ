import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.funckja_C import walidacja_formularza

NIEPRAWIDLOWE_FLAGI = [-1, 2, True, False, 1.0, 0.0, "1", "0", None]


@pytest.mark.parametrize(
    "nr_przesylki, oczekiwany",
    [
        ("", False),
        ("123456789", False),      # 9 cyfr (o 1 za mało)
        ("12345678901", False),    # 11 cyfr (o 1 za dużo)
        ("0000000000", True),      # 10 zer (dolna granica cyfr)
        ("9999999999", True),      # 10 dziewiątek (górna granica cyfr)
    ],
)
def test_dlugosc_numeru_przesylki_brzegowe(nr_przesylki, oczekiwany):
    assert walidacja_formularza(nr_przesylki, 1, 1, 0, "zgniecenie") is oczekiwany


@pytest.mark.parametrize(
    "nr_przesylki",
    [
        "123456789a",              # litera zamiast cyfry
        " 1234567890",             # spacja na początku
        "1234567890 ",             # spacja na końcu
        "12345-6789",              # znak specjalny (myślnik)
        "١٢٣٤٥٦٧٨٩٠",              # cyfry nie-ASCII (arabsko-indyjskie)
        1234567890,                # int zamiast str
        None,                      # brak wartości
    ],
)
def test_format_i_typ_numeru_przesylki(nr_przesylki):
    assert walidacja_formularza(nr_przesylki, 1, 1, 0, "zgniecenie") is False


@pytest.mark.parametrize(
    "przyjecie, zabezpieczenie, oznaczenia",
    [
        (0, 0, 0),
        (1, 1, 1),
    ],
)
def test_skrajne_poprawne_kombinacje_flag(przyjecie, zabezpieczenie, oznaczenia):
    assert (
        walidacja_formularza("1234567890", przyjecie, zabezpieczenie, oznaczenia, "brak")
        is True
    )


@pytest.mark.parametrize("wartosc", NIEPRAWIDLOWE_FLAGI)
def test_flaga_przyjecia_brzegowe(wartosc):
    assert walidacja_formularza("1234567890", wartosc, 1, 0, "zgniecenie") is False


@pytest.mark.parametrize("wartosc", NIEPRAWIDLOWE_FLAGI)
def test_flaga_zabezpieczenia_brzegowe(wartosc):
    assert walidacja_formularza("1234567890", 1, wartosc, 0, "zgniecenie") is False


@pytest.mark.parametrize("wartosc", NIEPRAWIDLOWE_FLAGI)
def test_flaga_oznaczen_brzegowe(wartosc):
    assert walidacja_formularza("1234567890", 1, 1, wartosc, "zgniecenie") is False


@pytest.mark.parametrize(
    "rodzaj_szkody",
    ["zgniecenie", "stluczenie", "zalanie", "brak", "zabrudzenie"],
)
def test_wszystkie_dozwolone_rodzaje_szkody(rodzaj_szkody):
    assert walidacja_formularza("1234567890", 1, 1, 0, rodzaj_szkody) is True


@pytest.mark.parametrize(
    "rodzaj_szkody",
    [
        "",
        "Zgniecenie",              # wielka litera
        "zgniecenie ",             # spacja na końcu
        " zgniecenie",             # spacja na początku
        "stłuczenie",              # polski znak zamiast ASCII
        None,
        123,
    ],
)
def test_nieprawidlowy_rodzaj_szkody_brzegowe(rodzaj_szkody):
    assert walidacja_formularza("1234567890", 1, 1, 0, rodzaj_szkody) is False