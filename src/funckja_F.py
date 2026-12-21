paczki = {
    "PACZKA001": {
        "status": "W transporcie",
        "lokalizacja": "Warszawa"
    },
    "PACZKA002": {
        "status": "Dostarczona",
        "lokalizacja": "Kraków"
    },
    "PACZKA003": {
        "status": "W sortowni",
        "lokalizacja": "Poznań"
    }
}


def wyszukaj_paczke(numer):
    return paczki.get(numer)