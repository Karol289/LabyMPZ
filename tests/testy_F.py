import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.funckja_F import wyszukaj_paczke

def test_istniejaca_paczka():
    assert wyszukaj_paczke("PACZKA001") == {
        "status": "W transporcie",
        "lokalizacja": "Warszawa"
    }


def test_dostarczona_paczka():
    assert wyszukaj_paczke("PACZKA002") == {
        "status": "Dostarczona",
        "lokalizacja": "Kraków"
    }


def test_paczka_w_sortowni():
    assert wyszukaj_paczke("PACZKA003") == {
        "status": "W sortowni",
        "lokalizacja": "Poznań"
    }


def test_nieistniejaca_paczka():
    assert wyszukaj_paczke("PACZKA999") is None

def test_pusty_numer():
    assert wyszukaj_paczke("") is None


def test_numer_none():
    assert wyszukaj_paczke(None) is None

def test_numer_za_krotki():
    assert wyszukaj_paczke("PACZKA01") is None


def test_numer_za_dlugi():
    assert wyszukaj_paczke("PACZKA0011") is None


def test_numer_jako_liczba():
    assert wyszukaj_paczke(1) is None