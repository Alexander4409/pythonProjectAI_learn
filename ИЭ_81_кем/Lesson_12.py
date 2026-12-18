#Инкапсуляция
class Person:
#атрибуты класса
    def __init__(self, name, age, company):
        self.__name = name
        self.__age = age
        self.company = company

#методы класса
    # сеттер возраста
    def set_age(self, age):
        if 0 < age <= 100:
            self.__age = age
        else:
            print("Некорректный возраст")
    #Геттер возраста



    def info(self):
        print(f'Name: {self.__name}\n'
              f' Age: {self.__age}\n'
              f' Company: {self.company}')


    def say_hi(self):
        print(f'Привет, я {self.__name}!')


#экземпляры класса
bob = Person("Bob", 45, "Microsoft")
mary = Person("Mary", 35, "Antropic")



bob.info()


