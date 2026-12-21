import json

# Symulacja bazy danych paczek w formacie JSON
PACZKI_JSON = """
[
    {"id": 1, "user_id": 10, "numer_przesylki": "PL1001", "status": "w drodze"},
    {"id": 2, "user_id": 20, "numer_przesylki": "PL1002", "status": "dostarczona"},
    {"id": 3, "user_id": 10, "numer_przesylki": "PL1003", "status": "nadana"},
    {"id": 4, "user_id": 30, "numer_przesylki": "PL1004", "status": "w magazynie"}
]
"""


def pobierz_paczki_uzytkownika(user_id: int) -> list[dict]:
    """
    Zwraca listę paczek przypisanych do danego użytkownika na podstawie danych z PACZKI_JSON.

    Założenia (kryteria akceptacji):
    - Parsuje string `PACZKI_JSON` (np. za pomocą json.loads).
    - Filtruje listę i zwraca tylko paczki, których pole 'user_id' jest równe `user_id`.
    - Jeśli użytkownik nie ma żadnych paczek, zwraca pustą listę [].
    """
    paczki = json.loads(PACZKI_JSON)
    return [paczka for paczka in paczki if paczka.get("user_id") == user_id]