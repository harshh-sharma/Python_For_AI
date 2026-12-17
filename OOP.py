# Object Oriented Programming

# Let's check your understanding before moving to constructors.
# Q1. What is the difference between a class and an object? Explain in your own words using a real-world example.

# Class is a blueprint or template of an objects that contains attribute and methods , an Object is an instance of a class 


class Student:
    pass


s1 = Student()
s2 = Student()

s1.name = "Harsh"
s2.name = "Rahul"

print(s1.name) # Harsh
print(s2.name) # Rahul
print(type(s1)) # <class 'student'>
print(s1 is s2) # False


# Q3. Write a program:

# Create a Student class and create two objects.

# Assign these attributes:
# - Student 1: name = "Amit", age = 22
# - Student 2: name = "Rahul", age = 24
# Print the name and age of both students.

class Student:
    pass

student1 = Student()
student2 = Student()

student1.name = "Amit"
student1.age = 22

student2.name = "Rahul"
student2.age = 26

print(student1.name, student1.age)
print(student2.name, student2.age)


# Q4. Conceptual question:
# If we create two objects from the same class, do they share the same instance attributes or have separate instance attributes? Explain why.

# yes they can share same instance attribute for example class student every student have there name , age , phone so they share same instance attribute but values are different




class Student:
    school = "ABC School"


s1 = Student()
s2 = Student()

s1.name = "Amit"
s2.name = "Rahul"

s1.school = "XYZ School"

print(s1.name) # Amit
print(s2.name) # Rahul

print(s1.school) # XYZ School
print(s2.school) # "ABC School"

print(Student.school)  # ABC School



# Self init

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


e1 = Employee("Amit", 30000)
e2 = Employee("Rahul", 45000)

e1.salary = 35000

print(e1.name) # Amit
print(e1.salary) # 35000
print(e2.salary) # 45000



# Q2. Write a class called Mobile with:
# - Constructor accepting brand, model, and price.
# - Store all three as instance attributes.
# - Create two objects with different values.
# - Print their details

class Mobile:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

m1 = Mobile("Samsung","A50",18000)
m2 = Mobile("Apple", "16", 1500000)

print(m1.brand, m1.model, m1.price)
print(m2.brand, m2.model, m2.price)



# Q3. Explain in your own words: Why do we write self.name = name instead of simply name = name inside __init__()?

# beacuse self represent object that they calling the constructor 



# Default
class Product:

    def __init__(self, name, price=100, quantity=1):
        self.name = name
        self.price = price
        self.quantity = quantity


p1 = Product("Laptop")
p2 = Product("Phone", 20000)
p3 = Product("Tablet", 15000, 2)

print(p1.price, p1.quantity) #1
print(p2.price, p2.quantity) # 1
print(p3.price, p3.quantity) # 2


# Q2. What is wrong with this constructor?
# class Employee:

#     def __init__(self, salary=30000, name):
#         self.salary = salary
#         self.name = name

# Explain the error and correct it.
# the error is after default argument non-default argument not come but in this code come the correct code is 

class Employee:

    def __init__(self, name, salary=30000):
        self.salary = salary
        self.name = name