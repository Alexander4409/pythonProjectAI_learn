# задачи

# import asyncio
# import time
#
#
#
# def time_manager(func):
#     def wrapper(*args,**qwargs):
#         start = time.time()
#         res = func(*args, **qwargs)
#         end = time.time()
#         print(f"Время выполнения : {end - start}")
#         return res
#     return wrapper
#
# async def func1(num):
#     print(num**2)
#     await asyncio.sleep(3)
#     print("Func1 завершил работу")
#
#
# async def func2(num):
#     print(num**0.2)
#     await asyncio.sleep(3)
#     print("Func2 завершил работу")
#
#
# async def main():
#
#     await func1(4)
#     await func2(4)
#
# @time_manager
# def taskmanager():
#     asyncio.run(main())
#
# taskmanager()

# <class '_asyncio.Task'> - частный случай футуры
# (<class '_asyncio.Future'>,) футура - оболочка которая оборачивает какой-либо
# код для его одновременного выполнения
# задача это что-то вроде ракетоносителей
