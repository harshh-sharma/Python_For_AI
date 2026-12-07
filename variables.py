# Exercise 1 — Basic variables
# Easy

# Create variables for:
# - Your name
# - Your age
# - Your city
# - Your current salary
# - Your employment status
# Print all five variables.


name = "Harsh sharma"
age = 25
city = "bhopal"
salary = 25000
employmentStatus = "active"

print(name,age,city,salary,employmentStatus);


# Exercise 2 — Multiple assignment
# Easy

# Assign three different values to three variables in a single statement. Print them.

a,b,c = 10, 20, 30;

print(a,b,c);

d,e,f = 100,100,100;


# Exercise 3 — Variable swapping
a,b = 10, 20;
a,b = b, a;

print(a,b)


# Predict the output
x = 10
y = x
x = 50

print(x) # 50
print(y) # 10
print(x is y) # False

# Explain why this output occurs.
# Beacuse first x refers to 10 then b also x reference so bound name identity object then x changes to 50 with new object reference so whencheck x is y they false beacuse there identity is different 



# Exercise 5 — Conceptual understanding
# Important

# Explain these three questions in your own words:
# 1. What is a variable in Python?
# 2. What happens internally when we write x = 10?
# 3. What is the difference between == and is?


# # 1. What is a variable in Python?
# Variable is like a container or temporary container that stores data 

# # 2. What happens internally when we write x = 10?
# python create a object with value 10 and then that object bound to x variable name 

# # 3. What is the difference between == and is?
# == checks equality and is check identity



a = [10, 20, 30]
b = a

b[0] = 100

print(a) # [100,20,30]
print(b) # [100, 20, 30]
print(a is b) # True

# Beacuse the object is list object we change list value not the list so there identity are same


a = [1, 2, 3]
b = [1, 2, 3]

print(a == b) # True
print(a is b) # false



x = 100
y = 100

print(x is y) # False beacuse is do identity check and both refer to different object 
print(x == y) # True beacuse == do equality check means value comparison

