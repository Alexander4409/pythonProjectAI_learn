# Абстрактные классы
# import abc - основная библиотека для создания абстрактных классов
# @abstractmethod - нужна для создания абстрактного метода

import abc
class Shape(abc.ABC):
    @abc.abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

rect = Rectangle(100, 200)
print(f"Площадь прямоугольника = {rect.area()}")

