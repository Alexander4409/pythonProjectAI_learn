# #ООП
# class Person:
# #атрибуты класса
#     def __init__(self, name, age, company):
#         self.name = name
#         self.age = age
#         self.company = company
#
# #методы класса
#     def info(self):
#         print(f'Name: {self.name}\n'
#               f' Age: {self.age}\n'
#               f' Company: {self.company}')
#
#
#     def say_hi(self):
#         print(f'Привет, я {self.name}!')
#
#
# #экземпляры класса
# bob = Person("Bob", 45, "Microsoft")
# mary = Person("Mary", 35, "Antropic")
#
# bob.info()
# mary.info()
#
# bob.say_hi()

#деконструкторы класса
import time

class Dish:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def cooked(self):
        print(f"блюдо {self.name} приготовлено")
#деструктор класса (вызывается при удалении объекта)
    def __del__(self):
        print(self.name, "блюдо съедено")


def waiter():
    shrims = Dish("Shrims", 100)
    shrims.cooked()
    time.sleep(2)

waiter()


