# генераторы
#return
# def get_numbers_return(num):
#     result = []
#     for i in range(num):
#         result.append(i)
#     return result
#
# my_list = get_numbers_return(100000000)
# print(my_list)



#yield
# def get_numbers_yield(num):
#     for i in range(num):
#         yield i
#
# gen = get_numbers_yield(10000000)
# #
#
# for i in range(10000000):
#     print(next(gen))

# import time
#
# def func1(num):
#     print(num**2)
#     time.sleep(3)
#     print("Func1 завершила работу")
#
#
# def func2(num):
#     print(num**0.5)
#     time.sleep(3)
#     print("Func2 завершила работу")
#
#
# def main():
#     func1(10)
#     func2(10)
#
#
# print(time.strftime("%X"))
# main()
# print(time.strftime("%X"))

#Асинхронный код

# import time
# import asyncio
#
# async def func1(num):
#     print(num**2)
#     await asyncio.sleep(3)
#     print("Func1 завершила работу")
#
#
# async def func2(num):
#     print(num**0.5)
#     await asyncio.sleep(3)
#     print("Func2 завершила работу")
#
#
# async def main():
#     task1 = asyncio.create_task(func1(10))
#     task2 = asyncio.create_task(func2(10))
#
#     await task1
#     await task2
#
#
# print(time.strftime("%X"))
# asyncio.run(main())
# print(time.strftime("%X"))


