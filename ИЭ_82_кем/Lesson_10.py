#ООП
class Person:
    def __init__(self, name, age, company):
        self.name = name
        self.age = age
        self.company = company


    def print_info(self):
        print(f"Name - {self.name} \n"
              f" Age - {self.age} \n"
              f" Company - {self.company}\n")

    def say_hello(self):
        print(f"Hello, my name is {self.name}!")


bob = Person("Bob", 23, "Microsoft")
mary = Person("Mary", 22, "General Electrics")



bob.say_hello()
mary.say_hello()



