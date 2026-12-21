# nr_przesylki -- 10cio cyfrowy numer przesylki
# przesylka_przyjeta_bez_zastrzezen -- 1/0
# zabezpieczenie_wew -- 1/0
# oznaczenia_ostrzegawcze -- 1/0
# rodzaj_szkody -- zgniecenie, stluczenie, zalanie, brak, zabrudzenie

DOZWOLONE_RODZAJE_SZKODY = {
    "zgniecenie",
    "stluczenie",
    "zalanie",
    "brak",
    "zabrudzenie",
}


def _czy_flaga_binarna(wartosc):
    return isinstance(wartosc, int) and not isinstance(wartosc, bool) and wartosc in (0, 1)


def walidacja_formularza(nr_przesylki, przesylka_przyjeta_bez_zastrzezen,
       zabezpieczenie_wew, oznaczenia_ostrzegawcze, rodzaj_szkody):
    if not isinstance(nr_przesylki, str) or len(nr_przesylki) != 10 or not (nr_przesylki.isascii() and nr_przesylki.isdigit()):
        return False

    if not _czy_flaga_binarna(przesylka_przyjeta_bez_zastrzezen):
        return False

    if not _czy_flaga_binarna(zabezpieczenie_wew):
        return False

    if not _czy_flaga_binarna(oznaczenia_ostrzegawcze):
        return False

    if not isinstance(rodzaj_szkody, str) or rodzaj_szkody not in DOZWOLONE_RODZAJE_SZKODY:
        return False

    return True
