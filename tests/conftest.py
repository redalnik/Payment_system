import pytest

from src.models import Category
from src.models import Product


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
