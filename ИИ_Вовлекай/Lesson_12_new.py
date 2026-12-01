#Полиморфизм - способность обращаться к объектам разных типов через единый интерфейс
# Переопределение функционала (динамический полиморфизм)


# class Person:
#     def __init__(self, name):
#         self.__name = name
#
#     @property
#     def name(self):
#         return self.__name
#
#     def display_info(self):
#         print(f"Имя: {self.__name}")
#
#
# class Student(Person):
#     def __init__(self, name, scholarship, university):
#         super().__init__(name)
#         self.university = university
#         self.__scholarship = 0
#         self.set_scholarship(scholarship)
#
#     def display_info(self):
#         super().display_info()
#         print(f"Университет: {self.university}")
#
#     @property
#     def scholarship(self):
#         return self.__scholarship
#
#     def set_scholarship(self, amount):
#         if amount < 0:
#             print("Ошибка: стипендия не может быть отрицательной!")
#         else:
#             self.__scholarship = amount
#
#     def study(self):
#         print(f"{self.name} учится. Стипендия: {self.__scholarship}")
#
# tom = Student("Tom", 500,"Cambrige")
#
# tom.display_info()