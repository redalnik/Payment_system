from typing import Optional


class Product:
    """Класс для представления товара в магазине"""
    name: str
    description: str
    price: float
    quantity: int

    def __init__(self, name: str, description: str = "", price: float = 0.0, quantity: int = 0):
        """Инициализация нового товара"""
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


class Category:
    """Класс для представления категории товаров в магазине"""
    name: str
    description: str
    products: list[Product]
    category_count: int = 0
    product_count: int = 0

    def __init__(self, name: str, description: str = "", products: Optional[list[Product]] = None):
        """Инициализация новой категории товаров"""
        self.name = name
        self.description = description
        self.products = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.products)
