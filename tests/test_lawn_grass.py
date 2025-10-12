import pytest

from src.lawn_grass import LawnGrass


def test_lawn_grass_creation(lawn_grass_1):
    assert isinstance(lawn_grass_1, LawnGrass)
    assert lawn_grass_1.name == "Газонная трава"
    assert lawn_grass_1.description == "Элитная трава для газона"
    assert lawn_grass_1.price == 500.0
    assert lawn_grass_1.quantity == 20
    assert lawn_grass_1.country == "Россия"
    assert lawn_grass_1.germination_period == "7 дней"
    assert lawn_grass_1.color == "Зеленый"


def test_lawn_grass_creation_with_different_values(lawn_grass_2):
    assert isinstance(lawn_grass_2, LawnGrass)
    assert lawn_grass_2.name == "Газонная трава"
    assert lawn_grass_2.description == "Элитная трава для газона"
    assert lawn_grass_2.price == 600.0
    assert lawn_grass_2.quantity == 15
    assert lawn_grass_2.country == "Китай"
    assert lawn_grass_2.germination_period == "10 дней"
    assert lawn_grass_2.color == "Синий"


def test_lawn_grass_add(lawn_grass_1, lawn_grass_2):
    assert isinstance(lawn_grass_1 + lawn_grass_2, int)
    assert lawn_grass_1 + lawn_grass_2 == 35


def test_lawn_grass_add_error(lawn_grass_1, smartphone_1):
    with pytest.raises(TypeError):
        lawn_grass_1 + smartphone_1
