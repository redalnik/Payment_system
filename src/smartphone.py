from src.models import Product


class Smartphone(Product):
    """Класс для представления смартфонов"""
    efficiency: float
    model: str
    memory: int
    color: str

    def __init__(self, name: str, description: str = "", price: float = 0.0, quantity: int = 0,
                 efficiency: float = 0.0, model: str = "", memory: int = 0, color: str = ""):
        """Инициализация нового объекта смартфона"""
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color

    def __add__(self, other: "Smartphone") -> int:
        """Сложение товаров: возвращает количество товара"""
        if type(other) is Smartphone:
            return self.quantity + other.quantity
        raise TypeError("Можно складывать только товары одинаковых классов")
