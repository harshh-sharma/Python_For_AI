# Clousers

def outer():
    name = "Python"

    def inner():
        print(name)

    return inner


result = outer()
result() # Python



def counter():
    count = 10

    def increment():
        nonlocal count
        count += 5
        return count

    return increment


result = counter()

print(result()) # 15
print(result()) # 20
print(result()) # 25




# Q3. Build your own closure

# Create a function multiplier(n).

# Requirements:
# - Outer function accepts n.
# - Inner function accepts value.
# - Inner function returns value * n.
# - Return the inner function.

def multiplier(n):
    def inner(value):
        return value * n
    return inner

double = multiplier(2)
triple = multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15