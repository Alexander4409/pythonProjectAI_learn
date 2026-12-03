import pandas as pd
import random
import os
import openpyxl
import csv
from openpyxl import load_workbook

data = pd.read_csv("data.csv", delimiter = ';')

def menu(input):
    print("Привет, это программа для датасетов. \n"
          "Выбери действие:")
    menu = input("1. Создать дата-сет\n"
                 "2. Расчитать ср.знач/медиану/дисперсию столбца в датасете\n"
                 "3. Выйти")
    if menu == 1:
        create_data()
    elif menu == 2:
        return True
    elif menu == 3:
        os.exit()
    else:
        print("Неизвестное число")

def create_data():
    wb = load_workbook("input.xlsx", data_only=True)
    ws = wb.active

    with open("output.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")
        for row in ws.iter_rows(values_only=True):
            writer.writerow(row)

    #не доделано 2 задача

def analyse_data():
    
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
