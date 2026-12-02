#передача именнованных параметров в неограниченном количестве

# def reg_host(owner_name, **pets):
#     print(f"Owner - {owner_name}")
#     for pet,pet_name in pets.items():
#         print(f"{pet}, {pet_name}")
#
# reg_host("John", dog = "Kairo", cat = ["Bastet", "Larry"], parrot = ["Flyer","Pooper"])

# анонимные функции  - lambda
# func = lambda num:num+1
#
#
# print(func(4))
#
# def func_1(num):
#     print(num+1)

# summ = lambda num1, num2: num1+num2
#
# print(summ(1,2))
# print(summ(1,4))
# print(summ(2,2))


#передача лямбда выражения в качестве параметра
# def do_operation(num1,num2,operation):
#     res = operation(num1,num2)
#     print(f"результат - {res}")
#
#
# do_operation(3,4, lambda num1,num2:num1+num2)
# do_operation(3,4, lambda num1,num2:num1-num2)
# do_operation(3,4, lambda num1,num2:num1*num2)


#вычисления лямбда-выражений при возвращении из функции

# def sel_oper(choice):
#     if choice == 1:
#         return lambda num1,num2:num1+num2
#     elif choice == 2:
#         return lambda num1, num2: num1 - num2
#
# operation = sel_oper(1)
# print(operation(1,2))


#асинхронный код




