import pytest
from src.funckja_B import get_recipient_contact


@pytest.fixture
def parcels_db():
    return {
        "PKG-101": {
            "recipient": {
                "full_name": "Jan Kowalski",
                "phone": "+48 500 600 700",
            },
            "weight_kg": 2.5,
            "internal_note": "Nie przekazywać kurierowi",
        }
    }


def test_returns_recipient_name_and_phone(parcels_db):
    result = get_recipient_contact("PKG-101", parcels_db)

    assert result == {
        "parcel_id": "PKG-101",
        "recipient_name": "Jan Kowalski",
        "phone": "+48 500 600 700",
    }


def test_does_not_leak_internal_fields(parcels_db):
    result = get_recipient_contact("PKG-101", parcels_db)

    assert "internal_note" not in result
    assert "weight_kg" not in result


def test_raises_key_error_for_unknown_parcel(parcels_db):
    with pytest.raises(KeyError):
        get_recipient_contact("PKG-999", parcels_db)