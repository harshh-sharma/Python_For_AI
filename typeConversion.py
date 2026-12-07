# Type conversion & typecasting

# Exercise 1 – Implicit conversion
a = 10
b = 5.5
result = a + b

print(result) # 15.5
print(type(result)) # <class 'float'>
print(type(a)) # <class 'int'>



# Exercise 2 – Explicit conversion
a = '100'
b = 20

result = int(a) + b
print(result) # 120
print(type(result))  # <class 'int'>

# Explain what int(a) does.
# int(a) converts a string type to int type that say explicite conversion


# Exercise 3 – Predict the output
print(int(10.99))  #10
print(int(-10.99)) # -10
print(float(10)) # 10.0
print(str(10) + str(20)) # 1020

# Write all four outputs and explain them.
# 1. 10 they conversts float type to int type
# 2. convert negative float to negative int
# 3. convert int type to float type
# . convert both int into str type then python do contentination beacuse they both str type


# Exercise 4 – Truthy and falsy
# print(bool(0))
# print(bool(-1))
# print(bool(''))
# print(bool('False'))
# print(bool([]))
# print(bool([0]))

# Identify which values are truthy and which are falsy. Explain why.
# 1. bool(0) False beacuse 0 is falsy value
# 2. bool(-1) True beacuse zero false , positive & negative are truthy value
# 3. bool("") False beacuse empty string are falsy
# 4. bool('False') True beacuse every non-empty string treat as truthy value
# 5 bool([]) False
# bool([0]) True 


# Exercise 5 – Practical program
# # Take two numbers from the user
# # Convert them into integers
# # Print their sum, difference and product

try:    
  first = int(input("Enter a first Number : "))
  second = int(input("Enter a second Number : "))

  print(first + second)
  print(first - second)
  print(first * second)


except ValueError:
    print("Enter a valid number")



# Exercise 6 – Find the error
age = input('Enter age: ')
print(age + 5)

# Why does this fail? Write the corrected version.
# Beacuse input returns by deafult string and we do addition between two different type so python give type error

