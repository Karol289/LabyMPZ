
def get_recipient_contact(parcel_id: str, parcels_db: dict) -> dict:
    """
    Zwraca dane kontaktowe odbiorcy paczki (imi� i nazwisko oraz numer telefonu)
    przeznaczone do wy�wietlenia na ekranie szczeg��w paczki u kuriera.

    Oczekiwany format wej�cia (parcels_db):
    {
        "PKG-101": {
            "recipient": {
                "full_name": "Jan Kowalski",
                "phone": "+48 500 600 700",
            },
            ...  # pozosta�e pola paczki (nie powinny by� zwracane)
        }
    }

    Oczekiwany format wyniku:
    {
        "parcel_id": "PKG-101",
        "recipient_name": "Jan Kowalski",
        "phone": "+48 500 600 700",
    }

    Wyj�tki:
    - KeyError: gdy paczka o podanym parcel_id nie istnieje w parcels_db.
    """
    return {
        "parcel_id": parcel_id,
        "recipient_name": parcels_db[parcel_id]["recipient"]["full_name"],
        "phone": parcels_db[parcel_id]["recipient"]["phone"]
    }
