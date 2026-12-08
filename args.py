# args
def test(*args):
    print(args)

test(10, 20, 30) # (10, 20, 30)
test("Python", "Java") # (Python, Java)
test() # ()


def calculate(*numbers):
    return len(numbers)

print(calculate(10, 20)) # 3
print(calculate(10, 20, 30, 40)) # 4

def test(a, *args):
    print(a)
    print(args)

test(100, 200, 300, 400) # 100 (200,300,400)


def test(a, *args):
    print(a)
    print(args)

test(100, 200, 300, 400) # 100 (200, 300, 400)

# Q4. Write a function
# Create find_sum(*args) that accepts any number of integers and returns their sum.

def find_sum(*args):
    total = 0
    for i in args:
        total += i
    return total

print(find_sum(10, 20))
print(find_sum(10, 20, 30, 40))
print(find_sum(5, 5, 5, 5, 5))

# Q5. Practical challenge
# Create a function named find_max(*args) that returns the largest number without using Python's built-in max() function.

def find_max(*args):
    largestNumber = float('-inf')
    for i in args:
        if largestNumber < i:
            largestNumber = i
    return largestNumber

print(find_max(20, 30, 40 , 50, 40))