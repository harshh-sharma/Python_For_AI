# Function in python

def demo():
    print("A")
    print("B")

print("C")
demo()
print("D")

#  C A B D


def calculate(a, b):
    print(a + b)

calculate(10, 20)
calculate(5, 15)

# 30 20


def test():
    return 50

x = test()
y = x + 20

print(x)
print(y)

# 50 70


def example():
    print("Start")
    return 100
    print("End")

result = example()
print(result)

#  start 100




# Q5. Write a function

# Create a function named is_even that:
# 1. Accepts one integer as an argument.
# 2. Checks whether the number is even or odd.
# 3. Returns True if even, otherwise False.
# 4. Call it with 10 and 7, and print both results.

def check_even_odd(number):
    if number % 2 == 0 :
        return True
    return False

result = check_even_odd(10)
print(result)
result = check_even_odd(7)
print(result)





def display(a, b, c):
    print(a, b, c)

display(10, 20, 30) # 10, 20, c


def display(a, b, c):
    print(a, b, c)

display(c=30, a=10, b=20) # 10 20 30 beacuse we are using keyword arguments


def display(name, age):
    print(name, age)

display("Harsh", age=26) # Harsh 26 and this is valid beacuse positional argument comes befor keyword argument



def display(name, age):
    print(name, age)

display(name="Harsh", 26) # syntax error comes beacuse after keyword argument not comes




# Write a function named calculate_bill that accepts:
# - price
# - quantity
# It should calculate and return the total bill.

# Call it using positional arguments and then using keyword arguments.

def calculate_bill(price, quantity):
    return price*quantity

print(calculate_bill(100, quantity=5))




def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Harsh") # Guest Harsh



def calculate(a, b=10):
    return a + b

print(calculate(5)) # 15
print(calculate(5, 20)) # 25


def introduce(name, age=25, city="Indore"):
    print(name, age, city)

introduce("Harsh", city="Bhopal")  # Harsh 25 indore


def test(a=10, b):
    return a + b

print(test(20)) # after default argument , positional arguments not comes


# Q5. Practical coding

# Write a function calculate_discount with:
# - price as a required parameter.
# - discount as a default parameter with value 10 (10%).
# - Return the final price after applying the discount.

def calculate_discount(price, discount=10):
    discount_amount = price * (discount / 100)
    final_price = price - discount_amount
    return final_price

print(calculate_discount(1000))     # 900
print(calculate_discount(1000, 20)) # 800


