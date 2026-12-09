# # Decorators
# def welcome():
#     print("Welcome")

# x = welcome
# y = x

# y()  # Welcome


# def first():
#     print("First function")

# def second(func):
#     print("Second function")
#     func()

# second(first)
# #Second function
# # First function


# # Q3. Write a function

# # Create:
# # - An outer function named calculator.
# # - An inner function named add.
# # - add should accept two numbers and return their sum.
# # - Return the inner function from calculator.
# # - Store the returned function in a variable and call it with 10, 20.
# # Expected output:
# # 30

# def calculator():
#     def add(a,b):
#         return a + b
#     return add

# total = calculator()
# print(total(10, 20))


def decorator(func):
    def wrapper():
        print("Start")
        func()
        print("End")
    return wrapper


@decorator
def welcome():
    print("Welcome to Python")


welcome()
#Start
# Welcome to python
# End

# Q2. Create your own decorator

# Create a decorator called my_decorator that:
# 1. Prints "Before calling function".
# 2. Executes the original function.
# 3. Prints "After calling function".

def my_decorator(func):
    def wrapper():
        print("Before Calling Function")
        func()
        print("After Calling Function")
    return wrapper

@my_decorator
def greet():
    print("I am a original function")


greet()


# Q3. Explain this statement
@my_decorator
def greet():
    print("Hello")

# Python make a function that works like a wrapper that arround original function call and we call that 



# Practice
# Try these three exercises.

# Q1. Apply your decorator to a function that accepts three positional arguments and returns their multiplication.
def new_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before calling function")
        result = func(*args, **kwargs)
        print("After calling function")
        return result
    return wrapper

@new_decorator
def multiplication(a,b,c):
    return a * b * c

print(multiplication(10,20,30))

# Q2. Apply it to a function that accepts name and city as keyword arguments and returns a greeting.

@new_decorator
def greeting(**kwargs):
    print(f"name: {kwargs["name"]}, city: {kwargs["city"]}")

greeting(name="Harsh", city="Indore")

# Q3. Why do we write return result inside the wrapper? What happens if we remove it?
# If we remove return from result so for those that return some value that not works so to cover all time of function we have to use return



from functools import wraps

def decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@decorator
def calculate(a, b):
    """Adds two numbers."""
    return a + b

print(calculate.__name__) # calculate
print(calculate.__doc__) # Adds two numbers
print(calculate(10, 20)) # 30

# Q2. What is the purpose of @wraps(func)?
# @Wraps helps to preserve original function there name , doc, annotation, module

def calculate(price: float, quantity: int) -> float:
    return price * quantity

print(calculate.__annotations__) # price:float, quantity:int : return float



# What will be the output if we reverse the decorators?

# @decorator_two
# @decorator_one
# def greet():
#     print("Hello Harsh")

greet()
# Decorator two - Before
# Decorator one - Before
# Hello Harsh
# Decorator one - After
# Decorator two After




# 3. Convert it into a decorator
# Here's our implementation:

import time

# def execution_timer(func):
#     start_time = time.perf_counter()
#     total = sum(range(1, 1000000))
#     end_time = time.perf_counter()
#     execution_time = end_time - start_time
#     print(execution_time)

def execution_timer(func):
    # total
    @wraps(func)
    def wrapper():
        start_time = time.perf_counter()
        func()
        end_time = time.perf_counter()
        print("Execution Time",end_time - start_time)

    return wrapper

@execution_timer
def calculate_time():
    total = 0
    for i in range(1, 10000000):
        total += i
    print(total)


calculate_time()






import time
from functools import wraps

def execution_timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start_time = time.perf_counter()

        result = func(*args, **kwargs)

        end_time = time.perf_counter()

        execution_time = end_time - start_time

        print(f"Execution Time: {execution_time:.6f} seconds")

        return result

    return wrapper


@execution_timer
def calculate_time():
    total = 0

    for i in range(1, 10_000_000):
        total += i

    return total


result = calculate_time()
print("Total:", result)


# 1. Understand the requirement
# Suppose we have this function:
# def create_user(name, age):    return f"User {name} created"

# Whenever someone calls this function, we want to automatically display:
# Function called: create_user
# Arguments: ('Harsh', 26)
# Keyword arguments: {}
# Return value: User Harsh created


# Instead of writing these print statements inside every function, we'll create a reusable decorator.

def logging_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(func.__name__)
        print("Argumenst : ",args)
        print("Keywords : ", kwargs)
        return func(*args, **kwargs)
    return wrapper

@logging_decorator
def loggin(name):
    print(f"user {name} is created")

loggin("Harsh")


@logging_decorator
def calculate_bill(price, quantity, discount=0):
    total = price * quantity
    discount_amount = total * discount / 100
    return total - discount_amount


result = calculate_bill(500, 3, discount=10)
print("Final:", result)

#function name
# agruments
# keywords arguments
# return value 








def repeat(times):

    def decorator(func):

        def wrapper():
            for i in range(times):
                func()

        return wrapper

    return decorator


@repeat(3)
def say_hello():
    print("Hello")


say_hello()

# Hello Hello  Hello


# Q2. Build it yourself

# Create a decorator called multiply_result(factor) that:
# - Accepts a factor as a parameter.
# - Decorates a function.
# - Calls the original function.
# - Multiplies its returned result by the factor.
# - Returns the final result.

def multiply_result(factor):
    def fresh_decorator(func):
        def wrapper(*args , **kwargs):
            result = func(*args, **kwargs)
            return factor * result
        return wrapper
    return fresh_decorator


@multiply_result(5)
def add(a, b):
    return a + b

print(add(10, 20))