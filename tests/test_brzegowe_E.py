import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pytest
from funckja_E import CalculateDeliveryCost


def test_zero_distance_and_zero_weight_standard():
    """Warunek brzegowy: zerowy dystans i zerowa waga zwracają opłatę bazową (10.00 PLN)."""
    assert CalculateDeliveryCost(0, 0) == 10.00


def test_zero_distance_and_zero_weight_express():
    """Warunek brzegowy: zerowy dystans i zerowa waga w opcji ekspresowej (15.00 PLN)."""
    assert CalculateDeliveryCost(0, 0, express_parcel=True) == 15.00


def test_small_positive_values():
    """Warunek brzegowy: bardzo małe dodatnie wartości dystansu i wagi."""
    # 10 + 0.1*0.5 + 0.1*2.0 = 10.25
    assert CalculateDeliveryCost(0.1, 0.1) == 10.25


def test_large_values_express():
    """Warunek brzegowy: bardzo duży dystans i duża waga w opcji ekspresowej."""
    # (10 + 10000*0.5 + 500*2.0) * 1.5 = 6010 * 1.5 = 9015.00
    assert CalculateDeliveryCost(10000, 500, express_parcel=True) == 9015.00


def test_negative_distance_raises_value_error():
    """Warunek brzegowy: ujemny dystans powinien zgłosić ValueError."""
    with pytest.raises(ValueError):
        CalculateDeliveryCost(-10, 2)


def test_negative_weight_raises_value_error():
    """Warunek brzegowy: ujemna waga powinna zgłosić ValueError."""
    with pytest.raises(ValueError):
        CalculateDeliveryCost(10, -5)


def test_none_input_raises_type_error():
    """Warunek brzegowy: przekazanie None jako parametru powinno zgłosić TypeError."""
    with pytest.raises(TypeError):
        CalculateDeliveryCost(None, 5)
