import pytest

from src.lawn_grass import LawnGrass
from src.models import Category
from src.models import Product
from src.smartphone import Smartphone


@pytest.fixture
def first_product():
    return Product("Samsung Galaxy S23 Ultra",
                   "256GB, Серый цвет, 200MP камера",
                   180000.0,
                   5)


@pytest.fixture
def second_product():
    return Product("Apple MacBook Pro",
                   "16GB, Серый цвет, 256GB SSD",
                   120000.0,
                   3)


@pytest.fixture
def first_category(first_product):
    return Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
        [first_product],
    )


@pytest.fixture
def second_category(second_product):
    return Category(
        "Ноутбуки",
        "Ноутбуки, как средство не только работы, но и развлечения",
        [second_product],
    )


@pytest.fixture
def reset_counters():
    """Фикстура для сброса счетчиков"""
    Category.category_count = 0
    Category.product_count = 0

@pytest.fixture
def smartphone_1():
    return Smartphone("Samsung Galaxy S23 Ultra",
                      "256GB, Серый цвет, 200MP камера",
                      180000.0,
                      5,
                      95.5,
                      "S23 Ultra",
                      256,
                      "Серый")
@pytest.fixture
def smartphone_2():
    return Smartphone("Apple iPhone 14 Pro Max",
                      "512GB, Белый цвет, 48MP камера",
                      160000.0,
                      3,
                      100.0,
                      "iPhone 14 Pro Max",
                      512,
                      "Белый")

@pytest.fixture
def lawn_grass_1():
    return LawnGrass("Газонная трава",
                      "Элитная трава для газона",
                      500.0,
                      20,
                      "Россия",
                      "7 дней",
                      "Зеленый")
@pytest.fixture
def lawn_grass_2():
    return LawnGrass("Газонная трава",
                      "Элитная трава для газона",
                      600.0,
                      15,
                      "Китай",
                      "10 дней",
                      "Синий")
