class PrintMixin:
    def __init__(self) -> None:
        # self.quantity = None
        # self.price = None
        # self.description = None
        # self.name = None
        print(repr(self))

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.name}, {self.description}, {self.price}, {self.quantity})"
