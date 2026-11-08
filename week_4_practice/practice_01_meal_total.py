"""Week 4 practice: calculate a meal total with tax and tip."""


def add_tax(meal: float, tax_rate: float) -> float:
    """Return the meal price after adding tax (for example, 0.0675 for 6.75%)."""
    # TODO: calculate the tax amount, then add it to meal.
    return meal + meal * tax_rate


def add_tip(meal_with_tax: float, tip_rate: float) -> float:
    """Return the taxed meal price after adding a tip based on that price."""
    # TODO: calculate the tip from meal_with_tax, then add it to meal_with_tax.
    return meal_with_tax + meal_with_tax * tip_rate


def round_total(total: float) -> float:
    """Return total rounded to two decimal places."""
    # TODO: use round() to round total to two decimal places.
    return round(total, 2)
