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
#__new__ -