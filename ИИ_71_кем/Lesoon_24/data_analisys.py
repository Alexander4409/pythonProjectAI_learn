#import pandas as pd
#import random
#
#data = pd.read_csv("data.csv", delimiter = ";")
#
#print(data.head(3))
#print(data.tail(3))
#
#print(data.sample(n=3))

import pandas as pd
import statistics
import numpy as np


data = pd.read_csv("data.csv", delimiter = ";")
print("текущее состояние:")
print(data)
def read_and_write ():
    user_chouse = input("введите то чnо вы хотите изменить ")
    new_value = input("введите то на что вы хотите изменить ")
    current_user = int(input("ввелите номер пользователя которого хотите изменить "))


    if user_chouse == "user ID":
        data.iloc[current_user, 0] = new_value
        print("текущее состояние:")
        print(data)
    elif user_chouse == "user name":
        data.iloc[current_user, 1] = new_value
        print("текущее состояние:")
        print(data)
    elif user_chouse == "age":
        data.iloc[current_user, 2] = new_value
        print("текущее состояние:")
        print(data)
    elif user_chouse == "ratings":
        data.iloc[current_user, 3] = new_value
        print("текущее состояние:")
        print(data)
    else:
        print("вы что то сдеталали не так")


mean_values = 0
def analytics():
    ratings_median_values = []
    for i in range(len(data)):
        ratings_median_values.append(data.iloc[i, 3])
    global mean_values
    for i in range(len(data)):
        mean_values += data.iloc[i, 3]

    print(f"среднее значение - {mean_values / len(data)}")
    print( np.median(ratings_median_values))



analytics()


user ID;user name;age;ratings
1111;Tom;11;10
2222;Bob;20;24
3333;Ivan;14;1
4444;Amelia;19;15
5555;Oliver;18;30
6666;Charlotte;21;13
7777;Liam;35;31
8888;Ethan;56;29
9999;Noah;12;9
1234;Lucas;15;25




analytics()
