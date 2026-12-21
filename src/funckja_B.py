def get_recipient_contact(parcel_id: str, parcels_db: dict) -> dict:
    """
    Zwraca dane kontaktowe odbiorcy paczki (imiê i nazwisko oraz numer telefonu)
    przeznaczone do wyœwietlenia na ekranie szczegó³ów paczki u kuriera.

    Oczekiwany format wejœcia (parcels_db):
    {
        "PKG-101": {
            "recipient": {
                "full_name": "Jan Kowalski",
                "phone": "+48 500 600 700",
            },
            ...  # pozosta³e pola paczki (nie powinny byæ zwracane)
        }
    }

    Oczekiwany format wyniku:
    {
        "parcel_id": "PKG-101",
        "recipient_name": "Jan Kowalski",
        "phone": "+48 500 600 700",
    }

    Wyj¹tki:
    - KeyError: gdy paczka o podanym parcel_id nie istnieje w parcels_db.
    """
    raise NotImplementedError("Funkcja nie zosta³a jeszcze zaimplementowana.")