# Decorators
def welcome():
    print("Welcome")

x = welcome
y = x

y()  # Welcome


def first():
    print("First function")

def second(func):
    print("Second function")
    func()

second(first)
#Second function
# First function


# Q3. Write a function

# Create:
# - An outer function named calculator.
# - An inner function named add.
# - add should accept two numbers and return their sum.
# - Return the inner function from calculator.
# - Store the returned function in a variable and call it with 10, 20.
# Expected output:
# 30

def calculator():
    def add(a,b):
        return a + b
    return add

total = calculator()
print(total(10, 20))