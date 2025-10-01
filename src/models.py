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

    @classmethod
    def new_product(cls, product_data: dict, products_list: list=None) -> "Product":
        """Создает новый объект Product из словаря с данными товара"""
        name = product_data.get("name", "Товар без наименования")
        description = product_data.get("description", "")
        price = float(product_data.get("price", 0.0))
        quantity = int(product_data.get("quantity", 0))
        for product in products_list or []:
            if product.name == name:
                product.quantity += quantity
                product.price = max(product.price, price)
                return product

        return cls(name, description, price, quantity)


class Category:
    """Класс для представления категории товаров в магазине"""
    name: str
    description: str
    __products: list[Product]
    category_count: int = 0
    product_count: int = 0

    def __init__(self, name: str, description: str = "", products: Optional[list[Product]] = None):
        """Инициализация новой категории товаров"""
        self.name = name
        self.description = description
        self.__products = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        """Добавление товара в категорию"""
        if product not in self.__products:
            self.__products.append(product)
            Category.product_count += 1

    @property
    def products(self) -> str:
        """Возвращает список товаров в виде строк из категории"""
        products_str = ""
        for product in self.__products:
            products_str += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"
        return products_str

