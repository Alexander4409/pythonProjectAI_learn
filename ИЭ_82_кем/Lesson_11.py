# #Инкапсуляция
# class Person:
# #атрибуты класса
#     def __init__(self, name, age, company):
#         self.__name = name
#         self.__age = age
#         self.company = company
#
# #методы класса
#     # сеттер возраста
#     def set_age(self, age):
#         if 0 < age <= 130:
#             self.__age = age
#         else:
#             print("Некорректный возраст")
#     #Геттер возраста
#     def get_age(self):
#         return self.__age
#
#
#     def info(self):
#         print(f'Name: {self.__name}\n'
#               f' Age: {self.__age}\n'
#               f' Company: {self.company}')
#
#
#     def say_hi(self):
#         print(f'Привет, я {self.__name}!')
#
#
# #экземпляры класса
# bob = Person("Bob", 45, "Microsoft")
# mary = Person("Mary", 35, "Antropic")
#
# bob.set_age(400)
#
# bob.info()

# # аннотации свойств
# class Person:
# #атрибуты класса
#     def __init__(self, name, age, company):
#         self.__name = name
#         self.__age = age
#         self.company = company
#
#
# #методы класса
#     @property
#     def age(self):
#         return self.__age
#
#     @age.setter
#     def age(self, age):
#         if 0 < age <= 130:
#             self.__age = age
#         else:
#             print("Некорректный возраст")
#
#
#     def info(self):
#         print(f'Name: {self.__name}\n'
#               f' Age: {self.__age}\n'
#               f' Company: {self.company}')
#
#
#     def say_hi(self):
#         print(f'Привет, я {self.__name}!')
#
#
# #экземпляры класса
# bob = Person("Bob", 45, "Microsoft")
# mary = Person("Mary", 35, "Antropic")
#
# bob.age = 700
#
# bob.info()

#наследование

class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    @property
    def name(self):
        return self.__name

    def display_info(self):
        print(f'Name: {self.__name},\n'
              f' Age: {self.__age}')


class Student(Person):

    def study(self):
        print(f'{self.name},is studying')

class Employee(Person):

    def work(self):
        print(f'{self.name},is working')


class WorkingStudent(Employee, Student):
    pass



mary = WorkingStudent('Mary', 23)
mary.display_info()
mary.study()
mary.work()
#написать код с множественным наследованием и расчетными методами
# подумать над промежуточным проектом
# ссылки на материал - https://docs-python.ru/tutorial/vstroennye-funktsii-interpretatora-python/funktsija-super/
# инкапсуляция - https://metanit.com/python/tutorial/7.2.php
# наследование - https://metanit.com/python/tutorial/7.3.php
super()




