class Product:
    def __init__(self, name, price):
        self.name = name
        self._price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Цена не может быть отрицательной")
        self._price = value

    def show_info(self):
        print(f"Товар: {self.name}")
        print(f"Цена: {self.price} руб.")


product = Product("Ноутбук", 50000)

product.show_info()

product.price = 55000
print("Новая цена:", product.price)

try:
    product.price = -100
except ValueError as error:
    print("Ошибка:", error)

print("Текущая цена:", product.price)
