def CalculateDeliveryCost(distance_km: float, weight_kg: float, express_parcel: bool = False) -> float:
    """Returns calculated delivery cost in PLN according to price list."""
    cost = 10.0 + distance_km * 0.5 + weight_kg * 2.0

    if express_parcel:
        cost *= 1.5

    return round(cost, 2)