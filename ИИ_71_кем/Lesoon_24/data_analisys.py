import pandas as pd
data = pd.read_csv("data.csv", delimiter = ";" )
print(data)
# задача 1
# вывести из вашей таблицы (10 строк) вывести первые 3, последние 3 и случайные 3
# (найти в интернете методы для этого) - http://pandas.geekwriter.ru/
# Задача 2
# сделать консольную программу для изменения датасета,
# программа должна поддерживать ввод вывод значений,
# пользователю дана возможность добавлять, изменять и удалять данные в ячейках датасета
# используйте функции и декораторы
# Задача 3
# Добавить функции аналитики данных, среднее значение, медиана, дисперсия
# коммит
import pandas as pd

file_name = "data.csv"
data = pd.read_csv(file_name, delimiter=";")


def save_data(data, file_name):
    data.to_csv(file_name, sep=";", index=False)
    print("Данные сохранены.")


def add_row(data):
    row = []
    for col in data.columns:
        val = input("Введите " + col + ": ")
        row.append(val)
    data.loc[len(data)] = row
    return data


def edit_cell(data):
    if data.empty:
        print("Таблица пуста.")
        return data
    row = int(input("Номер строки: "))
    col = input("Название столбца: ")
    data.loc[row, col] = input("Новое значение: ")
    return data


def delete_cell(data):
    if data.empty:
        print("Таблица пуста.")
        return data
    mode = input("1 - удалить строку, 2 - удалить ячейку: ")
    row = int(input("Номер строки: "))
    if mode == "1":
        data = data.drop(row)
        data = data.reset_index(drop=True)
    elif mode == "2":
        col = input("Название столбца: ")
        data.loc[row, col] = ""
    return data


def main():
    global data
    while True:
        print("Выберите действие:"
        "1. Показать таблицу"
        "2. Добавить строку"
        "3. Изменить ячейку"
        "4. Удалить ячейку / строку"
        "5. Сохранить и выйти"
        "0. Выйти без сохранения")

        choice = input("Ваш выбор: ")

        if choice == "1":
            print(data)
        elif choice == "2":
            data = add_row(data)
        elif choice == "3":
            data = edit_cell(data)
        elif choice == "4":
            data = delete_cell(data)
        elif choice == "5":
            save_data(data, file_name)
            break
        elif choice == "0":
            print("Выход без сохранения.")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")


main()
