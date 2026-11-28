# class Student:
#     def __init__(self, name: str, age: int):
#         self.name = name
#         self.age = age
#     def introduce(self):
#         return f"Salom, mening ismim {self.name}, I am {self.age} years old."
# s=Student("Usnat", 20)
# print(s.introduce())

# class NumberProcessor:
#     def __init__(self, numbers: list[int]):
#         self.numbers = numbers

#     def double(self) ->list[int]:
#         result=[]
#         for x in self.numbers:
#             result.append(x*2)
#         return result
# np=NumberProcessor([1,2,3])
# print(np.double())

# def my_decorator(func):
#     def wrapper():
#         print("Start")
#         func()
#         print("End")
#     return wrapper

# @my_decorator
# def say_hello():
#     print("Hello")
# say_hello()



def log_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Function {func.__name__} returned: {result}")
        return result
    return wrapper

class calculator:
    def __init__(self, a=None, b=None):
        self.a = a
        self.b = b

    @log_decorator
    def add(self) -> int:
        return self.a + self.b

    @log_decorator
    def multiply(self) -> int:
        return self.a * self.b
    
calc=calculator()
calc.a=5
calc.b=10
calc=calculator(calc.a,calc.b)
calc.add()
calc.multiply()