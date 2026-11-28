# class Numberfilter:
#     def __init__(self, numbers):
#         self.numbers = numbers
#     def even_filter(self):
#         return [num for num in self.numbers if num % 2 == 0]

#     def filter(self, threshold):
#         return [num for num in self.numbers if num > threshold]
# nf=Numberfilter([1,2,3,4,5,6])

# print(nf.even_filter())
# print(nf.filter(3))


# class Textprocessor:
#     def __init__(self, text):
#         self.text = text

#     def word_count(self):
#         return len(self.text.split())

#     def char_count(self):
#         return len(self.text)
    
#     def upper_case(self):
#         return self.text.upper()
#     def lower_case(self):
#         return self.text.lower()
    
# tp=Textprocessor("Hello World python")
# print(tp.lower_case())

# def my_decarator(func):
#     def wrapper(*args, **kwargs):
#         print(f"Calling function: {func.__name__}")
#         result = func(*args, **kwargs)
#         print(f"Function {func.__name__} returned: {result}")
#         return result
#     return wrapper

# @my_decarator
# def add(a,b):
#     return a+b
# print(add(2,3))


# def transaction_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Transaction started")
#         result = func(*args, **kwargs)
#         print("Transaction ended")
#         return result
#     return wrapper

# class bankaccount:
#     def __init__(self, balance=0):
#         self.balance = balance
#     @transaction_decorator
#     def deposit(self, amount):
#         self.balance += amount
#         print(f"Deposited: {amount}, New Balance: {self.balance}")

#     @transaction_decorator
#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient funds")
#         else:
#             self.balance -= amount
#             print(f"Withdrew: {amount}, New Balance: {self.balance}")
# account = bankaccount()
# account.deposit(100)
# account.withdraw(23)

# def auth_decorator(func):
#     def wrapper(*args, **kwargs):
#         username = input("Username: ")
#         password = input("Password: ")
#         if username == "admin" and password == "password":
#             print("Authentication successful")
#             return func(*args, **kwargs)
#         else:
#             print("Authentication failed")
#     return wrapper
# @auth_decorator
# def sensitive_operation():
#     print("Performing sensitive operation...")
# sensitive_operation()

# def log_decorator(func):
#     def wrapper(*args, **kwargs):
#         print(f"Calling function: {func.__name__}")
#         result = func(*args, **kwargs)
#         print(f"Function {func.__name__} returned: {result}")
#         return result
#     return wrapper


# class advancedcalculator:
#     def __init__(self, a=None, b=None):
#         self.a = a
#         self.b = b
#     @log_decorator
#     def add(self) -> int:
#         return self.a + self.b

#     @log_decorator

#     def multiply(self) -> int:
#         return self.a * self.b
#     @log_decorator
#     def divide(self) -> int:
#         if self.b == 0:
#             return "Cannot divide by zero"
#         return self.a / self.b
#     @log_decorator
#     def power(self) -> int:
#         return self.a ** self.b
# calc=advancedcalculator(5,2)
# calc.add()
# calc.multiply()
# calc.divide()
# calc.power()


# class calculator:
#     def __init__(self, a=None, b=None):
#         self.a = a
#         self.b = b

#     def add(self) -> int:
#         return self.a + self.b

#     def multiply(self) -> int:
#         return self.a * self.b
    
# class Advancedcalculator(calculator):
#         def subtract(self) -> int:
#             return self.a - self.b
# calc=Advancedcalculator(10,5)
# print(calc.subtract())
       
