#Атрибуты классов
# class Person:
#     class_type = "Person"
#     description = "Describes person"
#     def __init__(self, name):
#         self.__name = name
#
#
# tom = Person("Tom")
# bob = Person("Bob")
# print(tom.class_type)
# print(bob.class_type)

#атрибуты класса нужны для определения общих
# данных для всех объектов этого класса

# class Person:
#     default_name = "Undefined"
#
#     def __init__(self, name):
#         if name :
#             self.name = name
#         else:
#             self.name = Person.default_name
#
#
# tom = Person("Tom")
# bob = Person("")
#
# print(tom.name)
# print(bob.name)

#Ситуация совпадение атрибута класса и атрибута объекта

# class Person:
#     name = "undefined"
#
#     def print_name(self):
#         print(self.name)
#
# tom = Person()
# bob = Person()
#
# tom.print_name()
# bob.print_name()
#
# Person.name = "Some person"
# bob.name = "Bob"
# bob.print_name()
# tom.print_name()

#статические методы

# @staticmethod

# class Person:
#     __type = "Person"
#
#     @staticmethod
#     def display_type():
#         print(Person.__type)
#
#
# Person.display_type() # - обращение к статическому методу через имя класса
#
# tom = Person()
# tom.display_type()

#Перегрузка операторов

# class Counter:
#     def __init__(self, value):
#         self.value = value
#     def __add__(self, other):
#         return Counter(self.value + other)
#         return Counter(self.value + other.value)
#
#
# counter1 = Counter(10)
# counter3 = counter1 + 7
# print(counter3.value)

# истинность объекта
# __bool__
# преобразование объекта к True или False

# class Counter:
#     def __init__(self, value):
#         self.value = value
#     def __bool__(self):
#         return self.value > 0
#
#
# def test(counter):
#     if counter:print("Counter = True")
#     else:print("Counter = False")
#
# counter1 = Counter(10)
# test(counter1)
#
# counter2 = Counter(-20)
# test(counter2)

#объект counter в цикле while

# class Counter:
#     def __init__(self, value):
#         self.value = value
#     def __bool__(self):
#         return self.value > 0
#
# counter1 = Counter(10)
#
#
# while(counter1):
#     print("counter1: ", counter1.value)
#     counter1.value -=1

#Операторы возвращающие значение bool

class Counter:
    def __init__(self, value):
        self.value = value

    def __gt__(self, other):
        return self.value > other.value
    def __lt__(self, other):
        return self.value < other.value

counter1 = Counter(0)
counter2 = Counter(0)

if counter1>counter2:
    print("counter 1 больше чем counter2")
elif counter1<counter2:
    print("counter 1 меньше чем counter2")
else:
    print("counter 1 равен counter2")
