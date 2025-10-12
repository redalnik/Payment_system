import pytest

from src.smartphone import Smartphone


def test_smartphone_creation(smartphone_1):
    assert isinstance(smartphone_1, Smartphone)
    assert smartphone_1.name == "Samsung Galaxy S23 Ultra"
    assert smartphone_1.description == "256GB, Серый цвет, 200MP камера"
    assert smartphone_1.price == 180000.0
    assert smartphone_1.quantity == 5
    assert smartphone_1.efficiency == 95.5
    assert smartphone_1.model == "S23 Ultra"
    assert smartphone_1.memory == 256
    assert smartphone_1.color == "Серый"


def test_smartphone_creation_with_different_values(smartphone_2):
    assert isinstance(smartphone_2, Smartphone)
    assert smartphone_2.name == "Apple iPhone 14 Pro Max"
    assert smartphone_2.description == "512GB, Белый цвет, 48MP камера"
    assert smartphone_2.price == 160000.0
    assert smartphone_2.quantity == 3
    assert smartphone_2.efficiency == 100.0
    assert smartphone_2.model == "iPhone 14 Pro Max"
    assert smartphone_2.memory == 512
    assert smartphone_2.color == "Белый"


def test_smartphone_add(smartphone_1, smartphone_2):
    assert isinstance(smartphone_1 + smartphone_2, int)
    assert smartphone_1 + smartphone_2 == 8


def test_smartphone_add_error(smartphone_1, lawn_grass_1):
    with pytest.raises(TypeError):
        smartphone_1 + lawn_grass_1
