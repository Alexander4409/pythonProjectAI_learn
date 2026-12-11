# # #ООП
# class Person:
# #атрибуты класса
#     def __init__(self, name, age, company):
#         self.name = name
#         self.age = age
#         self.company = company
#
# #методы класса
#     def print_info(self):
#         print(f"Name - {self.name} \n"
#               f" Age - {self.age} \n"
#               f" Company - {self.company}\n")
#
#     def say_hello(self):
#         print(f"Hello, my name is {self.name}!")
#
# #создание сущности (экземпляра класса)
# bob = Person("Bob", 23, "Microsoft")
# mary = Person("Mary", 22, "General Electrics")
#

# import time
#
# class Dish:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
# #метод для удаления сущности класса
#     def __del__(self):
#         print(f'Блюдо - {self.name} употреблено пользователем')
#
#
# def cooker():
#     carbonara = Dish('carbonara', 100)
#     time.sleep(3)
#     print(carbonara.name)
#     print(carbonara.price)
#     time.sleep(3)
#
# cooker()

#Инкапсуляция
# class Person:
#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age
#
#     def print_info(self):
#         print(self.__name)
#         print(self.__age)
#
# tom = Person("Tom", 18)
# tom.print_info()
# tom.age = 10000
# #для изменения приватных артибутов нужно знать название класса
# tom._Person__name = "Spider man"
# tom.print_info()


#геттеры и сеттеры
# class Person:
#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age
#
# # сеттер возраста
#     def set_age(self, age):
#         if 0 < age < 120:
#             self.__age = age
#         else:
#             print("Недопустимый возраст")
#
# # геттер
#     def get_age(self):
#         return self.__age
#
#     def set_name(self, name):
#         self.__name = name
#
#     def print_info(self):
#         print(self.__name)
#         print(self.__age)
#
#
# tom = Person("Tom", 18)
# tom.print_info()
# tom.set_age(-140)
# tom.print_info()

# аннотации свойств

class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

        # геттер
    @property
    def age(self):
        return self.__age
# сеттер возраста
    @age.setter
    def age(self, age):
        if 0 < age < 120:
            self.__age = age
        else:
            print("Недопустимый возраст")


    def set_name(self, name):
        self.__name = name

    def print_info(self):
        print(self.__name)
        print(self.__age)