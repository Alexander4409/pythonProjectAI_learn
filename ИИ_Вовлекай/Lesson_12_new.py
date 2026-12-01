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

#проверка типа объекта
# isinstance(obj,type - на принадлежность к которому выполняется проверка)


# class Person:
#
#     def __init__(self, name):
#         self.__name = name
#
#     @property
#     def name(self):
#         return self.__name
#
#     def do_nothing(self):
#         print(f"{self.name} does nothing")
#
#
# class Employer(Person):
#
#     def work(self):
#         print(f"{self.name} works")
#
#
# class Student(Person):
#
#     def study(self):
#         print(f"{self.name} studies")
#
#
# def actions(person):
#     if isinstance(person,Student):
#         person.study()
#     elif isinstance(person,Employer):
#         person.work()
#     elif isinstance(person,Person):
#         person.do_nothing()
#
# tom = Employer("Tom")
# bob = Student("Bob")
# sam = Person("Sam")
#
# actions(tom)
# actions(bob)
# actions(sam)

#пример полиморфизма
# num1 = 1
# num2 = 1
#
# print(num1+num2)
#
# #конкатенация
# str_1 = "q"
# str_2 = "w"
#
# print(str_1+str_2)

#полиморфизм в функциях
# print(len("Hi Python"))
# print(len(["Pyton", "C#", "C++"]))

#Полиморфизм в классах

# class Cat:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#
#     def info(self):
#         print(f"Animal - Cat\n"
#               f"Name - {self.name}\n"
#               f"Age - {self.age} ")
#
#
#     def make_sound(self):
#         print("Meow")
#
#
# class Dog:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#
#     def info(self):
#         print(f"Animal - Dog\n"
#               f"Name - {self.name}\n"
#               f"Age - {self.age} ")
#
#
#     def make_sound(self):
#         print("Bark")
#
#
# cat1 = Cat("Bastet", 2.5)
# dog1 = Dog("Kairo", 5)
#
# for animal in (cat1, dog1):
#     animal.make_sound()
#     animal.info()
#     animal.make_sound()


#Полиморфизм + наследование
# переопределение метода

from math import pi

class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        pass

    def info(self):
        return "Фигура 2 D"

    def __str__(self):
        return self.name


class Sqaure(Shape):
    def __init__(self,length):
        super().__init__("Square")
        self.length = length

    def area(self):
        return self.length**2

    def info(self):
        return "Каждый угол квадрата равен 90 градусов"


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return pi*self.radius**2

sqare1 = Sqaure(4)
circle1 = Circle(7)

print(sqare1)
print(circle1.area())
print(sqare1.area())
print(sqare1.info())




