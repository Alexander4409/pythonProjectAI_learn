import statistics
import pandas as pd

data = pd.read_csv("data.csv", delimiter=";", names=['name', 'mark', 'age'])

while True:
    choice = input("""
1. add new value
2. delete value
3. print file
4. exit
5. print dispersion
""")
    if choice == '1':
        x = input("colm(name mark age) --- ")
        y = int(input("row --- "))
        value = input("value --- ")
        data[x] = data[x].replace(data[x][y], value)
        print(value)
        print(data[x][y])
        print(data)
    elif choice == '2':
        x = input("colm(name mark age) --- ")
        y = int(input("row --- "))
        data[x] = data[x].replace(data[x][y], '')
        print(data)
    elif choice == '3':
        print(data)
    elif choice == '4':
        print(data["age"][1])
        break
    elif choice == '5':
        res = []
        for i in range(len(data["age"]) - 1):
            res.append(int(data["age"][i + 1]))
        print(res)
        sum = 0
        for i in res:
            sum += i

        s = statistics.pvariance(res)
        print(s)
        print(sum / (len(res)))
#мжельский кирилл
