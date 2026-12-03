# import pandas as pd
# data = pd.read_csv("data.csv", delimiter=";")
# 
# print(data.head(3))
# print(f"\n {data.tail(3)}")
# print(f"\n {data.sample(3)}")

import pandas as pd

data = pd.read_csv("data.csv", delimiter=";")

def menu():
    while True:
        print("Выберите действие:\n"
              "1) удалить ячейку\n"
              "2) изменить ячейку")
        print(data)
        ans = input("Ответ: ")

        if ans == "1":
            print("Выберите ячейку для удаления: ")
            while True:
                ans = input("Ответ: ")
                data.drop(["0", "1"])
                print(data)
        else:
            print("выберите ячейку для изменения: ")
            while True:
                ans = input("Ответ: ")
                del data[ans]

menu()
