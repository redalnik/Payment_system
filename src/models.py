from typing import List
from typing import Optional

from src.base_product import BaseProduct
from src.print_mixin import PrintMixin


class Product(BaseProduct, PrintMixin):
    """Класс для представления товара в магазине"""
    name: str
    description: str
    __price: float
    quantity: int

    def __init__(self, name: str, description: str = "", price: float = 0.0, quantity: int = 0):
        """Инициализация нового товара"""
        if quantity <= 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity
        super().__init__()

    def __str__(self) -> str:
        """Возвращает строковое представление товара"""
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    # def __add__(self, other: "Product") -> int:
    #     """Сложение товаров: возвращает количество товара"""
    #     if type(other) is Product:
    #         return self.quantity + other.quantity
    #     raise TypeError("Можно складывать только товары одинаковых классов")

    def __add__(self, other: "BaseProduct") -> float:
        """Сложение товаров: возвращает сумму произведений цены на количество"""
        # if not isinstance(other, Product):
        if type(other) is not Product:
            raise TypeError("Можно складывать только объекты класса Product")
        return (self.__price * self.quantity) + (other.price * other.quantity)

    @classmethod
    def new_product(cls, product_data: dict, products_list: Optional[List['Product']] = None) -> "Product":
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

    @property
    def price(self) -> float:
        """Возвращает цену товара"""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """Устанавливает новую цену товара"""
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        elif new_price < self.__price:
            confirm_price = input(
                f" Введите 'y' для подтверждения изменения цены на {new_price} руб., для отмены введите 'n': ")
            if confirm_price.lower() == "y":
                self.__price = new_price
                print(f"Новая цена {new_price} установлена.")
            else:
                print(f"Цена не изменена на {new_price} руб.")
        else:
            self.__price = new_price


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

    def __str__(self) -> str:
        """Строковое представление категории"""
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def add_product(self, product: Product) -> None:
        """Добавление товара в категорию"""
        if product not in self.__products:
            if isinstance(product, Product):
                self.__products.append(product)
                Category.product_count += 1
            else:
                raise TypeError("Можно добавлять только объекты класса Product")

    @property
    def products(self) -> str:
        """Возвращает список товаров в виде строк из категории"""
        products_str = ""
        for product in self.__products:
            products_str += f"{str(product)}\n"
        return products_str

    def middle_price(self) -> float:
        """Возвращает средний ценник всех товаров в категории"""
        try:
            total_price = sum(product.price * product.quantity for product in self.__products)
            total_quantity = sum(product.quantity for product in self.__products)
            return round(total_price / total_quantity, 1)
        except ZeroDivisionError:
            return 0.0