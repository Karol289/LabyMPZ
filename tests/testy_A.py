
from src.funckja_A import pobierz_paczki_uzytkownika

def test_zwraca_tylko_paczki_danego_uzytkownika():
    wynik = pobierz_paczki_uzytkownika(10)
    assert len(wynik) == 2
    assert all(p["user_id"] == 10 for p in wynik)


def test_zwraca_paczki_z_poprawnymi_danymi():
    wynik = pobierz_paczki_uzytkownika(20)
    assert len(wynik) == 1
    assert wynik[0]["numer_przesylki"] == "PL1002"
    assert wynik[0]["status"] == "dostarczona"


def test_zwraca_pusta_liste_gdy_brak_paczek():
    wynik = pobierz_paczki_uzytkownika(99)
    assert wynik == []