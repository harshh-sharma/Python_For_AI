# generators in Python
def demo():
    print("Start")

    yield 10

    print("Middle")

    yield 20

    print("End")


result = demo()

print("A") # A

print(next(result)) # Start # 10

print("B") # B

print(next(result)) # middle 20
 
print("C") # C


# Q1. Predict the output:
def numbers():
    print("Starting")

    yield 1
    yield 2
    yield 3

    print("Finished")


for num in numbers():
    print(num) # Starting 1 2 3 Finished

print("Outside") # outside

# Q2. Build a generator
# Create a generator function called count_numbers(n) that generates numbers from 1 to n using yield.

# Expected usage:
# for number in count_numbers(5):
#     print(number)
#     1
# 2
# 3
# 4
# 5



def count_numbers(n):
    for i in range(1, n+1):
        yield i



for i in count_numbers(10):
    print(i)


# Q1. Predict the output:
numbers = (x * 2 for x in range(1, 4))

print(next(numbers)) # 2
print(next(numbers)) # 4
print(next(numbers)) # 6

# Q2. Explain the difference:
a = [x * x for x in range(1, 6)]
b = (x * x for x in range(1, 6))

# first we calculate using list compression that run once calculate all in one time but in generator express they not calculate all in one time instead they calculate we ask them and that also called as lazy evaluation
# What is stored in a and b?
# a stored list of calculated value that comes list compression
# b stored generator object


# Q3. Build a generator expression
# Create a generator expression that produces only even numbers from 1 to 20, then print all its values using a for loop.

x = (i % 2 == 0 if i else None for i in range(1,21))
for i in x:
    print(i)





# Predict the output
def generate():
    yield 10
    yield 20
    yield 30


result = generate()

print(next(result)) # 10
print(next(result)) # 20

for value in result:
    print(value) # 30

print("Loop finished") # Loop finished

for value in result:
    print(value) # not run beacuse our generator is exhausted if we want to run again we have to create generator again




    # Predict the output
def numbers():
    yield 1
    yield 2


def letters():
    yield "A"
    yield "B"


def combined():
    yield "Start"
    yield from numbers()
    yield from letters()
    yield "End"


for value in combined():
    print(value) # start 1 2 A B End



# Q2. Build it yourself

# Create three generator functions:
# - generate_even() → produces 2, 4, 6.
# - generate_odd() → produces 1, 3, 5.
# - generate_all() → combines both using yield from.

def generate_even():
    yield 2
    yield 4
    yield 6

def generate_odd():
    yield 1
    yield 3
    yield 5

def generate_all():
    yield from generate_even()
    yield from generate_odd()


for i in generate_all():
    print(i)



# Predict output
    def demo():
        yield 100
        yield 200
        return "Finished"
        yield 300


result = demo()

print(next(result)) # 100
print(next(result)) # 200

try:
    print(next(result))
except StopIteration as error:
    print("Generator stopped:", error.value) # Finished



# Predict the output

def demo():
    print("A")
    yield 10

    print("B")
    yield 20

    print("C")


result = demo()

print("1") # 1

print(next(result)) # A 10

print("2") # 2

print(next(result)) # B 20

print("3") # 3

# print(next(result)) # C



# Predict the output
def numbers():
    yield 10
    yield 20
    yield 30


result = numbers()

print(next(result)) # 10

result.close() # close the generator 

print("After closing") # After Closing

try:
    print(next(result)) # raises  StopIteration
except StopIteration:
    print("Generator is closed")  # Generator is closed



#  Predict the output

def calculate():
    x = yield 10
    print("x =", x)

    y = yield 20
    print("y =", y)

    yield x + y


result = calculate()

print(next(result)) # 10
print(result.send(5)) # 5 20
print(result.send(15)) # 15 20





# 1. Understand the requirement
# Suppose we send these values:
# - 10
# - 20
# - 30
# - 40
# The generator should maintain the total:

def running_total():
    total = 0
    while True:
     number = yield total
     total += number


result = running_total()
next(result)  # Start the generator
print(result.send(10))
print(result.send(20))
print(result.send(30))
print(result.send(40))


# Your practice
# Modify the generator to calculate a running product instead of a running total.

def running_product():
    product = 1
    while True:
        value = yield product
        product *= value

result = running_product()
next(result)
print(result.send(1))
print(result.send(2))
print(result.send(3))
print(result.send(4))
print(result.send(5))



# Predict the output 
def numbers():
    try:
        yield 10
        yield 20
    except ValueError:
        print("Error caught")

    yield 30
    yield 40


result = numbers()
 
print(next(result)) # 10
print(result.throw(ValueError)) # Error caught 30
print(next(result)) # 40



# Predict the output
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator)) # 10
print(next(iterator)) # 20
print(next(iterator)) # 30

# Predict the output

numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator)) # 10
print(next(iterator)) # 20
print(next(iterator)) # 30
print(next(iterator)) # StopIteration



numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator)) # 10
print(next(iterator)) # 20

new_iterator = iter(numbers)  

print(next(new_iterator)) # 30
print(next(iterator)) # Exception comes StopIteration

# Beacuse iterator remember there position so beacuse that still 30 comes not re-create again




def my_generator():
    yield 10
    yield 20
    yield 30

gen = my_generator()

print(iter(gen) is gen) # True
print(next(gen))  # 10
print(next(gen)) # 20