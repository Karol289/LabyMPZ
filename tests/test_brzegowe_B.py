from src import funckja_A


def test_pusta_baza(monkeypatch):
    monkeypatch.setattr(funckja_A, "PACZKI_JSON", "[]")
    assert funckja_A.pobierz_paczki_uzytkownika(10) == []


def test_id_zero():
    assert funckja_A.pobierz_paczki_uzytkownika(0) == []


def test_ujemne_id():
    assert funckja_A.pobierz_paczki_uzytkownika(-1) == []


def test_bardzo_duze_id():
    assert funckja_A.pobierz_paczki_uzytkownika(999999999) == []


def test_ostatni_uzytkownik():
    wynik = funckja_A.pobierz_paczki_uzytkownika(30)
    assert len(wynik) == 1
    assert wynik[0]["numer_przesylki"] == "PL1004"


def test_jedyna_paczka(monkeypatch):
    dane = '[{"id": 1, "user_id": 10, "numer_przesylki": "PL1001", "status": "nadana"}]'
    monkeypatch.setattr(funckja_A, "PACZKI_JSON", dane)

    wynik = funckja_A.pobierz_paczki_uzytkownika(10)

    assert len(wynik) == 1
    assert wynik[0]["numer_przesylki"] == "PL1001"