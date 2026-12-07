# Python Operators 



# 1. Arithmetic operators
# print(10 // 3)
# print(-10 // 3)
# print(10 % 3)
# print(2 ** 3 ** 2)

# Predict all four outputs. Explain why negative floor division gives its result and how exponentiation is evaluated.
# when we floor divison so in case of negative , they round off value of negative number and exponentiation evaluest from right to left 

print(10 // 3)  # 3
print(-10 // 3) # -4
print(10 % 3) # 1
print( 2 ** 3 ** 2) # 512


# 2. Comparison operators
a = 10
b = 20
print(a < b) # True
print(a == b) # False
print(10 <= 10 <= 20) # True

# Predict the outputs and explain the chained comparison.
# Python gives you chained comparison , python evalutes like this 10 <= 10 and 10 <= 20


# 3. Logical operators
print(10 and 20) # 20
print(0 and 20) # 0
print(10 or 20)  # 10
print(0 or 20) # 20
print(not 10) # False

# Predict all five outputs. Explain why the first four are not necessarily Boolean values.
# Beacuse logical operators result based on operands 

# 4. Short-circuit evaluation
print(10 or (1 / 0)) # 10
print(0 and (1 / 0)) # 0

# Will either expression raise ZeroDivisionError? Explain why.
# Not raise ZeroDivisionError error beacuse in first case 10 is truthy so or operator not check second beacuse first is already truthy and in case of second value first operand is false so and operator goes to second 


# 5. Membership operators
items = [10, 20, 30]
print(20 in items) # True
print(40 not in items) # True

user = {'name': 'Harsh', 'age': 26}
print('Harsh' in user) # False
print('name' in user) # True

# Predict the outputs. Explain how membership works with dictionaries.
# in operator check whether name key present in dict or not if present they give True otherwise False



# 6. Identity operators
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print(a == b) # True
print(a is b) # True
print(a == c) # True
print(a is c) # False

# Explain all four outputs using object identity and equality.
# a == c they quality comparison happens so it depends on value so they give True
# a is b give True beacuse is works on identity opertor
# a == c Same as first they works equality comparsion
# a is c gives False beacuse is works on identity and there identity are different


# 7. Operator precedence
result = 10 + 5 * 2 ** 2 - 6 // 3
print(result) # 28

# Calculate the output step by step, following operator precedence.
# first 2 ** 2 happens 
# then 5 * 4 happens
# then 6 // 3 happens
# then 10 + 20 - 2 the result is 28


# 8. Practical program
# Take a number from the user.
# Check whether it is divisible by both 3 and 5.
# Print an appropriate message.

# Write the complete Python program using logical and arithmetic operators.

try:
   number = int(input("Enter a number: "))
   if(number % 3 and number % 5):
      print(number, " is divisible by bothn 3 and 5")
   else:
      print(number," is not divisible by both")
except ValueError:
   print("Enter a valid value ");