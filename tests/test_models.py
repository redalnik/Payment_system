from unittest.mock import patch

import pytest

from src.models import Category
from src.models import Product


def test_product(first_product):
    assert first_product.name == "Samsung Galaxy S23 Ultra"
    assert first_product.description == "256GB, Серый цвет, 200MP камера"
    assert first_product.price == 180000.0
    assert first_product.quantity == 5


def test_category(first_category):
    assert first_category.name == "Смартфоны"
    assert first_category.description == ("Смартфоны, как средство не только коммуникации, но и получения "
                                          "дополнительных функций для удобства жизни")
    products_str = first_category.products
    assert "Samsung Galaxy S23 Ultra" in products_str
    assert "180000.0 руб." in products_str
    assert "Остаток: 5 шт." in products_str


def test_product_count(reset_counters, first_product, second_product):
    assert Category.product_count == 0
    cat1 = Category("Категория 1", "", [first_product])
    assert cat1.product_count == 1
    cat2 = Category("Категория 2", "", [second_product])
    assert cat2.product_count == 2


def test_category_count(reset_counters, first_category, second_category):
    assert Category.category_count == 2


def test_price_getter(first_product):
    assert first_product.price == 180000.0


def test_price_setter_increase(first_product):
    first_product.price = 200000.0
    assert first_product.price == 200000.0


def test_price_setter_negative(first_product):
    with patch('builtins.print') as mock_print:
        first_product.price = -100.0
        mock_print.assert_called_with("Цена не должна быть нулевая или отрицательная")
    assert first_product.price == 180000.0


def test_price_setter_zero(first_product):
    with patch('builtins.print') as mock_print:
        first_product.price = 0
        mock_print.assert_called_with("Цена не должна быть нулевая или отрицательная")


@patch('builtins.input', return_value='y')
def test_price_setter_decrease_confirmed(mock_input, first_product):
    with patch('builtins.print') as mock_print:
        first_product.price = 150000.0

    mock_input.assert_called_once()
    assert first_product.price == 150000.0
    mock_print.assert_any_call("Новая цена 150000.0 установлена.")


def test_add_new_product(first_category, second_product):
    first_category.add_product(second_product)
    assert "Apple MacBook Pro" in first_category.products


def test_new_product_creates_product():
    product_data = {
        "name": "Телефон",
        "price": "10000.0",
        "quantity": "5"
    }
    product = Product.new_product(product_data)
    assert product.name == "Телефон"
    assert product.price == 10000.0
    assert product.quantity == 5


def test_quantity_adds_up(first_product):
    product_data = {
        "name": "Samsung Galaxy S23 Ultra",
        "quantity": "3"  # Добавляем 3 к существующим 5
    }
    result = Product.new_product(product_data, [first_product])
    assert result.quantity == 8  # 5 + 3


def test__add__(first_product, second_product):
    result = first_product + second_product
    assert result == (first_product.price * first_product.quantity) + (second_product.price * second_product.quantity)


def test_init_with_quantity_zero():
    with pytest.raises(ValueError, match="Товар с нулевым количеством не может быть добавлен"):
        Product("Samsung Galaxy S23 Ultra", "phone", quantity=0)


def test_middle_price_zero_quantity():
    category_empty = Category("Пустая категория", "Категория без продуктов", [])
    assert category_empty.middle_price() == 0.0
