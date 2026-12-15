# Абстрактные классы
# import abc - основная библиотека для создания абстрактных классов
# @abstractmethod - нужна для создания абстрактного метода

# import abc
# class Shape(abc.ABC):
#     @abc.abstractmethod
#     def area(self):
#         pass
#
#
# class Rectangle(Shape):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     def area(self):
#         return self.width * self.height
#
# rect = Rectangle(100, 200)
# print(f"Площадь прямоугольника = {rect.area()}")
#

# #пример обучения нейросети используя абстрактный класс
# import abc
#
# class Layer(abc.ABC):
#
#     @abc.abstractmethod
#     # прямой проход превращение входных данных в выходные
#     def forward(self, inputs):
#         pass
#
#     @abc.abstractmethod
#     # Обратный проход градиент ошибки и обновления весов
#     def backward(self, grad):
#         pass
#
#     def debug_step(self, inputs, fake_grad):
#         out = self.forward(inputs)
#         print(f"[{self.__class__.__name__}] вход {inputs}, --> Выход {out}")
#         self.backward(fake_grad)
#
# #слой активации (входной слой)
# class ReLULayer(Layer):
#     def forward(self, inputs):
#         return [max(0, x) for x in inputs]
#
#     def backward(self, grad):
#         print(f"Входной слой пропустил {grad}")
#
# #Линейный слой который умножает вход на вес
# class SimpleDense(Layer):
#
#     def __init__(self,weight):
#         self.weight = weight
#
#     def forward(self, inputs):
#         return [x * self.weight for x in inputs]
#
#     def backward(self, grad):
#         self.weight -= 0.1 * grad
#         print(f'Второй слой обновил вес {self.weight:.2f}')
#
# # Кто - то написал свой слой (сигмоида) но забыл реализовать метод возврата ошибки
#
# class BrokenSigmoid(Layer):
#
#     def forward(self, inputs):
#         return [1/(1+ 2.71**-x) for x in inputs]
#
# #Проверка
#
# network = [SimpleDense(weight=2.0), ReLULayer()]
#
# data = [-1,3]
#
# for layer in network:
#     layer.debug_step(data, fake_grad = 0.5)
#
# bad_layer = BrokenSigmoid()

#SOLID