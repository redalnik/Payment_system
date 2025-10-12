from src.models import Product


class LawnGrass(Product):
    """Класс для представления газонной травы"""
    country: str
    germination_period: str
    color: str

    def __init__(self, name: str, description: str = "", price: float = 0.0, quantity: int = 0,
                 country: str = "", germination_period: str = "", color: str = ""):
        """Инициализация нового объекта газонной травы"""
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color

    def __add__(self, other: "LawnGrass") -> int:
        """Сложение товаров: возвращает количество товара"""
        if type(other) is LawnGrass:
            return self.quantity + other.quantity
        raise TypeError("Можно складывать только товары одинаковых классов")
