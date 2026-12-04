# import asyncio
#
# async def func_1(num):
#     print(num**2)
#     await asyncio.sleep(3)
#     print("Func_1 Работу завершил")
#
#
# async def func_2(num):
#     print(num**0.5)
#     await asyncio.sleep(3)
#     print("Func_2 Работу завершил")
#
#
#
# async def main():
#     task1 = asyncio.create_task(func_1(4))
#     task2 = asyncio.create_task(func_2(4))
#
#     print(type(task1))
#     print(task1.__class__.__bases__)
#
#     await task1
#     await task2
#
#
# asyncio.run(main())

# <class '_asyncio.Task'> - частный случай футуры предназначен для декорирования корутины
# (<class '_asyncio.Future'>,) - декоратор для асинхронной функции который
# позволяет переключаться между асинхронными
# задачами, а точками переключения служит ключевое слово await

import time


def time_manager(func):
    def wrapper(*args,**qwargs):
        start = time.time()
        res = func(*args, **qwargs)
        end = time.time()
        print(f"Время выполнения : {end - start}")
        return res
    return wrapper

#
#
# import asyncio
#
# async def func_1(num):
#     print(num**2)
#     await asyncio.sleep(3)
#     print("Func_1 Работу завершил")
#
#
# async def func_2(num):
#     print(num**0.5)
#     await asyncio.sleep(3)
#     print("Func_2 Работу завершил")
#
#
#
# async def main():
#
#     await func_1(4)
#     await func_2(4)
#
#
#
# @time_manager
# def manager():
#     asyncio.run(main())
#
#
# manager()


#Многопоточное программирование
# однопоточная программа

# def heavy(num):
#     for i in range(1,num):
#         for j in range(1,num):
#             i**j
#
# @time_manager
# def sequential(num):
#     for i in range(num):
#         heavy(500)
#     print(f"{num} - циклов вычислений завершено ")
#
#
# sequential(80)

# 80 - циклов вычислений завершено
# Время выполнения : 29.832934856414795

#Многопоточный режим работы

import multiprocessing


import multiprocessing
import time

def heavy(num, cycle, proc):
    for i in range(1,num):
        for y in range(1,num):
            i ** y

    print(f'Циклы - {cycle}, поток - {proc}')

def sequential(calc, proc):
    print(f'Запускаем поток {proc}')
    for cycle in range(calc):
        heavy(500, cycle, proc)
    print(f'{calc} - циклов вычислений закончено. Процессор - {proc}')


def processesed(procs, calc):
    #procs - количество ядер процессора
    #calc - количество операций на ядро

    processes = []

    for proc in range(procs):
        pro = multiprocessing.Process(target=sequential, args=(calc,proc))
        processes.append(pro)
        pro.start()

    for pro in processes:
        pro.join()


if __name__ == "__main__":
    start = time.time()

    num_of_proc = multiprocessing.cpu_count()
    calc = 80 // num_of_proc + 1
    processesed(num_of_proc,calc)
    end = time.time()
    print(f" всего ядер в процессоре - {num_of_proc} ")
    print(f" на каждом ядре произведено {calc} циклов вычислений")
    print(f" итого {num_of_proc*calc} циклов за время -  {end - start}")