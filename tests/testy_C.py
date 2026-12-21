from funkcja_C import walidacja_formularza
import pytest


def test_poprawne_dane():
    assert walidacja_formularza(
        "1234567890", 1, 1, 0, "zgniecenie"
    ) == True


def test_nieprawidlowy_numer_przesylki():
    assert walidacja_formularza(
        "12345", 1, 1, 0, "zgniecenie"
    ) == False


def test_nieprawidlowa_wartosc_przyjecia():
    assert walidacja_formularza(
        "1234567890", 2, 1, 0, "zgniecenie"
    ) == False


def test_nieprawidlowe_zabezpieczenie():
    assert walidacja_formularza(
        "1234567890", 1, 5, 0, "zgniecenie"
    ) == False


def test_nieprawidlowe_oznaczenia():
    assert walidacja_formularza(
        "1234567890", 1, 1, 3, "zgniecenie"
    ) == False


def test_nieprawidlowy_rodzaj_szkody():
    assert walidacja_formularza(
        "1234567890", 1, 1, 0, "porysowanie"
    ) == False

test_poprawne_dane()
test_nieprawidlowy_numer_przesylki()
test_nieprawidlowa_wartosc_przyjecia()
test_nieprawidlowe_zabezpieczenie()
test_nieprawidlowe_oznaczenia()
test_nieprawidlowy_rodzaj_szkody()
