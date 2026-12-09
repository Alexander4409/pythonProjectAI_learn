#Мета классы
class UpperAtteMeta(type):
    def __new__(mcs, name, bases, namespace, **kwargs):
        attrs = {
            k if k.startswith('__') else k.upper(): v
            for k, v in namespace.items()
        }
        return super().__new__(mcs, name, bases,attrs,**kwargs)

class Config(metaclass=UpperAtteMeta):
    debug = True


print(Config.DEBUG)


#__prepare__ - создает словарь для тела класса до выполнения его кода
#__new__ - создает и возвращает сам объект класса
#__init__ - настраивает уже созданный класс
#__call__ - Срабатывает при создании экземпляра этого класса


# Напишите метакласс DocRequiredMeta, который запрещает создавать классы
# без строки документации (docstring) и выбрасывает исключение TypeError, если её нет.
#
# Условие задачи
#
# Создайте метакласс DocRequiredMeta, унаследованный от type.
# При объявлении любого класса с этим метаклассом проверяйте наличие непустого атрибута __doc__
# в пространстве имён namespace.
# Если строки документации нет или она состоит только из пробелов, выбрасывайте TypeError
# с понятным сообщением (например, f"Класс {name} должен иметь docstring").
# Если docstring есть, класс должен создаваться как обычно.
#
# Пример использования
# class GoodService(metaclass=DocRequiredMeta):
#     """Сервис для работы с заказами."""
#     pass
#
#
# # Должно выбросить TypeError:
# class BadService(metaclass=DocRequiredMeta):
#     pass