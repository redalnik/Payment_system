from src.models import Category


def test_product(first_product):
    assert first_product.name == "Samsung Galaxy S23 Ultra"
    assert first_product.description == "256GB, Серый цвет, 200MP камера"
    assert first_product.price == 180000.0
    assert first_product.quantity == 5


def test_category(first_category):
    assert first_category.name == "Смартфоны"
    assert first_category.description == ("Смартфоны, как средство не только коммуникации, но и получения "
                                          "дополнительных функций для удобства жизни")
    assert len(first_category.products) == 1
    assert first_category.products[0].name == "Samsung Galaxy S23 Ultra"


def test_product_count(reset_counters, first_product, second_product):
    assert Category.product_count == 0
    cat1 = Category("Категория 1", "", [first_product])
    assert cat1.product_count == 1
    cat2 = Category("Категория 2", "", [second_product])
    assert cat2.product_count == 2


def test_category_count(reset_counters, first_category, second_category):
    assert Category.category_count == 2
