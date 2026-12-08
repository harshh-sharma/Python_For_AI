# map function

numbers = [1, 2, 3, 4]
result = map(lambda n: n + 10, numbers)
print(list(result)) # [11, 12, 13, 14]

# Q2. Convert all numbers into their squares.
numbers = [2, 4, 6, 8]

def square(n):
    return n*n

result = map(square, numbers)
print(list(result))

# Or using lambda
result = map(lambda n : n * n , numbers)
print(list(result))


# Q3. Convert a list of strings into uppercase.
names = ["harsh", "rahul", "amit"]
result = map(lambda str : str.upper(), names)
print(list(result))


# Q4. Convert temperatures from Celsius to Fahrenheit using map().

# Formula:
# \[
# F = (C \times 9/5) + 32
# \]

temperatures = [0, 20, 30, 40]
result = map(lambda n : ((n*9/5) + 32), temperatures)
print(list(result))