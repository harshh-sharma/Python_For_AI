# // reduce() function

from functools import reduce
numbers = [2, 3, 4]
result = reduce(lambda a, b: a * b, numbers)
print(result)  # 24



# Q2. Calculate the sum using reduce().
numbers = [10, 20, 30, 40]

result = reduce(lambda a,b: a * b, numbers)
print(result)


# Q3. Find the maximum number using reduce().
numbers = [10, 45, 20, 80, 30]

result = reduce(lambda a,b : a if a > b else b, numbers)
print(result)

# Q4. Calculate the total price with a starting value of 100.
prices = [200, 300, 400]
result = reduce(lambda a,b: a + b , prices , 100)
print(result)



