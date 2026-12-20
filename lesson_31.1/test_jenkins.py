import pytest


def calculate_discount(price: float, discount_percent: float) -> float:
    if not 0 <= discount_percent <= 100:
        raise ValueError("Знижка має бути в межах від 0 до 100%")
    return round(price * (1 - discount_percent / 100), 2)


@pytest.mark.parametrize(
    "price, discount, expected",
    [
        (100.0, 10, 90.0),
        (250.0, 50, 125.0),
        (80.0, 0, 80.0),
        (40.0, 0, 40.0),
    ],
)
def test_calculate_discount_valid(price, discount, expected):
    assert calculate_discount(price, discount) == expected


def test_calculate_discount_invalid():
    with pytest.raises(ValueError):
        calculate_discount(100.0, 120)


def test_string_formatting():
    assert "jenkins".upper() == "JENKINS"