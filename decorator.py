# 带参数的方法装饰器
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("before func perform")
        func(*args, **kwargs)
        print("after func perform")
    return wrapper

@my_decorator
def greet(name):
    print("hello " + name)

greet("alice")

# 类装饰器
def log_class(cls):
    class Wrapper(cls):
        def __init__(self, *args, **kwargs):
            self.wrapped = cls(*args, **kwargs)
        def __getattr__(self, name):
            return getattr(self.wrapped, name)
        def display(self):
            print(f"调用{cls.__name__}.display())前")
            self.wrapped.display()
            print(f"调用{cls.__name__}.display())后")
    return Wrapper

@log_class
class MyClass:
    def display(self):
        print("这是MyClass.display()")

obj = MyClass()
obj.display()


class SingletonDecorator:
    """类装饰器，使目标类变成单例模式"""

    def __init__(self, cls):
        self.cls = cls
        self.instance = None

    def __call__(self, *args, **kwargs):
        """拦截实例化过程，确保只创建一个实例"""
        if self.instance is None:
            self.instance = self.cls(*args, **kwargs)
        return self.instance


@SingletonDecorator
class Database:
    def __init__(self):
        print("Database 初始化")

db1 = Database()
db2 = Database()
print(db1 is db2)  # True，说明是同一个实例


class MyClass:
    @staticmethod
    def static_method():
        print("This is a static method.")

    @classmethod
    def class_method(cls):
        print(f"This is a class method of {cls.__name__}.")

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

# 使用
MyClass.static_method()
MyClass.class_method()

obj = MyClass()
obj.name = "Alice"
print(obj.name)