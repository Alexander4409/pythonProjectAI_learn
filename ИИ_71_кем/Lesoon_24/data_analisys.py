import pandas as pd
data = pd.read_csv("data.csv", delimiter = ";" )
print(data)
# задача 1
# вывести из вашей таблицы (10 строк) вывести первые 3, последние 3 и случайные 3
# (найти в интернете методы для этого) - http://pandas.geekwriter.ru/

from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent
path = BASE / "data.csv"

df = pd.read_csv(path, sep=None, engine="python", encoding="utf-8-sig")

print("Первые 3 строки:\n",    df.head(3), "\n")
print("Последние 3 строки:\n", df.tail(3), "\n")
print("Случайные 3 строки:\n", df.sample(3), "\n")


# Задача 2
# сделать консольную программу для изменения датасета,
# программа должна поддерживать ввод вывод значений,
# пользователю дана возможность добавлять, изменять и удалять данные в ячейках датасета
# используйте функции и декораторы

import pandas as pd

FILE = "data.csv"
df = pd.read_csv(FILE, sep=None, engine="python").astype(object)


def save_after(func):
    def wrapper():
        func()
        df.to_csv(FILE, index=False)
        print(df)
    return wrapper


@save_after
def add_row():
    df.loc[len(df)] = [input(f"{col}: ") for col in df.columns]


@save_after
def edit_cell():
    row = int(input("номер строки: "))
    col = input("столбец: ")
    df.at[row, col] = input("новое значение: ")


@save_after
def delete_cell():
    row = int(input("номер строки: "))
    col = input("столбец: ")
    df.at[row, col] = None


while True:
    print("\n1 - показать\n2 - добавить строку\n3 - изменить ячейку\n4 - удалить значение\n0 - выход")
    choice = input("выбор: ")
    if choice == "1":
        print(df)
    elif choice == "2":
        add_row()
    elif choice == "3":
        edit_cell()
    elif choice == "4":
        delete_cell()
    elif choice == "0":
        break

# Задача 3 
# Добавить функции аналитики данных, среднее значение, медиана, дисперсия

import pandas as pd

FILE = "data.csv"
df = pd.read_csv(FILE, sep=None, engine="python").astype(object)


def save_after(func):
    def wrapper():
        func()
        print(df)
        try:
            df.to_csv(FILE, index=False)
        except PermissionError:
            print(f"!! Не сохранено: закройте {FILE} в Excel и повторите действие")
    return wrapper


@save_after
def add_row():
    df.loc[len(df)] = [input(f"{col}: ") for col in df.columns]


@save_after
def edit_cell():
    row = int(input("номер строки: "))
    col = input("столбец: ")
    df.at[row, col] = input("новое значение: ")


@save_after
def delete_cell():
    row = int(input("номер строки: "))
    col = input("столбец: ")
    df.at[row, col] = None


def stats():
    for col in df.columns:
        s = pd.to_numeric(df[col], errors="coerce").dropna()
        if s.empty:
            continue
        print(f"{col}: среднее = {s.mean():.2f} | медиана = {s.median():.2f} | дисперсия = {s.var():.2f}")


while True:
    print("\n1 - показать\n2 - добавить строку\n3 - изменить ячейку"
          "\n4 - удалить значение\n5 - аналитика\n0 - выход")
    choice = input("выбор: ")
    if choice == "1":
        print(df)
    elif choice == "2":
        add_row()
    elif choice == "3":
        edit_cell()
    elif choice == "4":
        delete_cell()
    elif choice == "5":
        stats()
    elif choice == "0":
        break      
      
# коммит
