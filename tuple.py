# Tuple in python

#  Ques: 1
numbers = (10, 20, 30, 40, 50)

print(numbers[1]) # 20
print(numbers[-1]) # 50
print(numbers[1:4]) # (20, 30, 40)

# Ques: 2
a = (10)
b = (10,)

print(type(a)) #  <class 'int' >
print(type(b)) # <class 'tuple' >


# Ques : 3
numbers = 10, 20, 30

print(type(numbers)) # <class 'tuple'>
print(numbers[::-1]) # (30, 20, 10)


# Question 4 — Coding

# Create a tuple containing five numbers and:
# 1. Print its first element.
# 2. Print its last element.
# 3. Print its middle three elements.
# 4. Print the tuple in reverse.

tup = 10, 20, 30, 40, 50
print(tup[0])
print(tup[-1])
print(tup[1:4])
print(tup[: :-1])



# 
numbers = (10, 20, 30)
numbers[1] = 100 # Error raises TypeError

print(numbers)



# 
data = ([1, 2], [3, 4])

data[0].append(5)

print(data) # ([1, 2, 5], [3, 4])




# 
numbers = (10, 20, 30)

del numbers 

print(numbers) # Raise error beacuse numbers not exist


# 
data = ([10, 20], [30, 40])
data[0][0] = 100 # beacuse here we change inside list that is mutable 

# or
data[0] = [100, 200] # but here we change the element present in tuple on index 0


# 
numbers = (10, 20, 10, 30, 10)

print(numbers.count(10))  # 3
print(numbers.index(30)) # 3



# 
a = (1, 2, 3)
b = (4, 5)

print(a + b) # (1, 2, 3, 4, 5)
print(b * 2) # (4, 5, 4, 5)

# 
numbers = (5, 10, 15, 20, 25)

print(len(numbers)) # 5
print(sum(numbers)) # 75
print(max(numbers)) # 25
print(15 in numbers) # True

# Coading
numbers = (10, 20, 30, 20, 40, 20, 50)

# Then:
# 1. Count how many times 20 appears.
# 2. Find the first index of 20.
# 3. Check whether 100 exists.
# 4. Calculate the sum of all elements.
# 5. Create a new tuple by concatenating (60, 70).

numbers = (10, 20, 30, 20, 40, 20, 50)
print(numbers.count(20))
print(numbers.index(20))
print(100 in numbers)
print(numbers + (60 + 70))



# Q1. Predict the output:
data = ("Python", 3.14, 100)

a, b, c = data

print(a) # "Python"
print(b) # 3.14
print(c) # 100

# Predict the output
numbers = (10, 20, 30, 40, 50, 60)

first, *middle, last = numbers

print(first) # 10
print(middle) # [20, 30, 40, 50]
print(last) # 60

# Find out the error
numbers = (1, 2, 3, 4)
a, b, *c, d = numbers
print(a, b, c, d) # 1, 2, [3], 4

# Is this valid? If yes, predict the output.


# Q4. Coding exercise:

# Write a function get_user() that returns three values:
# - Name
# - Age
# - City
# Call the function and unpack the returned values into three separate variables.

def get_user(name, age, city):
    return name, age, city

name, age, city = get_user("Harsh", 27, "Bhopal")
print(name, age, city)


# 
def calculate():
    return 10 + 20, 50 - 10

result = calculate()
print(result) # (30, 40)


# Practice
# Q1. Predict the output:
data = ("Python", "Java", "C++")

for item in data:
    print(item) # Python Java C++


# 
numbers = (5, 10, 15, 20)
for index, value in enumerate(numbers, start=1):
    print(index, value) # 1 10 2 15 3 20

    

numbers = (10, 20, 30, 40, 50, 60)

# Write a program to:
# 1. Print every element.
# 2. Print only even numbers.
# 3. Calculate the sum without using sum().
# 4. Find the largest number without using max().

for i in numbers:
    print(i)

for i in numbers:
    if i%2 == 0:
        print(i)

sum =0
for i in numbers:
    sum += i

print(sum)

largest_element = float("-inf")
for i in numbers:
    if largest_element < i:
        largest_element =  i

print(largest_element)



# Practice
# Q1. Which of these can be used as dictionary keys?
a = (10, 20) # used as dicictonary keys
b = (10, [20, 30]) # Not
c = ("Python", "Java") # Yes
d = (10, 20.5, True) # Yes


data = (10, 20, 30)

print(data == (10, 20, 30)) # True
print(data is (10, 20, 30)) # False


print(hash(10))
print(hash((10, 20)))


# Q1. Predict the output:
data = (10, 20, 30, 40)

print(data[1]) # 20
print(data[-2]) # 30
print(data[::-1]) # [40, 30, 20, 10]

# Q2. What happens here?
data = (10, 20, 30)
data[1] = 100 # Error Raises
print(data) 

# Explain why.
    # Tuples are immutable in nature

# Q3. Predict the output:
data = (10, 20, 10, 30, 10)

print(data.count(10)) # 3
print(data.index(30)) # 1


# Q4. Predict the output:
numbers = (10, 20, 30, 40, 50)

first, *middle, last = numbers

print(first) # 10
print(middle) # [20, 30,40]
print(last) # 50

# Q5. Hashability:
# Which tuples are hashable?
a = (10, 20, 30)  # yes
b = (10, [20, 30]) # no beacuse list is mutable
c = ("Python", (10, 20)) # yes
d = (10, {20, 30}) # no beacuse set is mutable




# Q6. Coding challenge

# Write a function called analyze_numbers(numbers) that:
# 1. Accepts a tuple of numbers.
# 2. Calculates the total without using sum().
# 3. Finds the largest number without using max().
# 4. Returns both values as a tuple.
# 5. Unpacks the returned values and prints them.

def analyze_numbers(numbers):
    total,largest_element = 0, float("-inf")
    for i  in numbers:
        if(largest_element < i):
            largest_element = i
        total += i
    return total, largest_element

total, minimum = analyze_numbers((10, 20, 30, 90))
print(total, minimum)
    