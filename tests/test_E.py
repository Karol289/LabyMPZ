import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pytest
from funckja_E import CalculateDeliveryCost

def test_CalculateDeliveryCost_Standard_ReturnsBaseKmKgSum():
    # Arrange / Act
    result = CalculateDeliveryCost(20, 3)
    # Assert: 10 + 20*0.5 + 3*2 = 26
    assert result == 26.00

def test_CalculateDeliveryCost_Express_Returns150Percent():
    result = CalculateDeliveryCost(20, 3, express_parcel=True)
    # 26 * 1.5 = 39
    assert result == 39.00

def test_CalculateDeliveryCost_Fractional_RoundsTo2Decimals():
    result = CalculateDeliveryCost(3.333, 1)
    # 10 + 1.6665 + 2 = 13.6665 -> 13.67
    assert result == 13.67