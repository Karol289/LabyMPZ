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