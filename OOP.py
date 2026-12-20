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



# Q1. Which method creates the object: __new__() or __init__()?
# __new__() create an object and __init__() intialize the object

# Q2. What is the difference between self and cls?
# self repersent the caller object but cls i don't know


class Demo:

    def __new__(cls):
        print("A")
        return super().__new__(cls)

    def __init__(self):
        print("B")


obj = Demo()




# 7. Let's test your understanding
# Q1. When we execute:
# s1 = Student()

# Which method is responsible for creating the object, and which method initializes it?
# __new__() method is responsible for creating object and __init__() method is used to initialize the object

# Q2. Why does __new__() receive cls instead of self?
# beacuse __new__() wants to known which class object is created 



# Q3. Suppose we create two objects:
# s1 = Student()
# s2 = Student()

# Will self refer to the same object or different objects during their respective initialization calls? Explain.

# self reperesent different object during there respective initialization

# Q4. Predict the output and explain the execution order.

class Demo:

    def __new__(cls):
        print("1. New called")
        return super().__new__(cls)

    def __init__(self):
        print("2. Init called")
        self.value = 100


obj = Demo()
# 1. New Called 
# then
# 2. Init Called

print("3. Object ready") # 3. Object ready
print(obj.value) # 100


# Q5. What happens if __new__() returns None instead of a newly created instance? Will Python call __init__()?
# if __new__() returns none so python not calls init beacuse for which object called init 









# Test

class Employee:

    company = "ABC Ltd"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


e1 = Employee("Amit", 30000)
e2 = Employee("Rahul", 40000)

Employee.company = "XYZ Ltd"

e1.company = "PQR Ltd"

print(e1.company) # PQR Ltd
print(e2.company) # XYZ Ltd
print(Employee.company) # XYX Ltd



# Let's find the error correct it
# class Counter:

#     count = 0

#     def __init__(self):
#         count += 1


# c1 = Counter()
# c2 = Counter()

# print(Counter.count)



class Counter:

    count = 0

    def __init__(self):
        self.count += 1


c1 = Counter()
c2 = Counter()

print(Counter.count) # 0

# Explain why the original code fails and how you would correct it.
# In original code we not using self and we using inside iinit so in that case count of class changes not instances so we use self.count




# Q3. Practical coding exercise
# Create a BankAccount class with:
# - Class variable: bank_name = "State Bank".
# - Instance variables: account_holder and balance.
# - Create two accounts with different holders and balances.
# - Change the bank name using the class itself.
# - Print both account details and the bank name.

class BankAccount:
    bank_name = "State Bank"

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance


a1 = BankAccount("Harsh", 100000)
a2 = BankAccount("Amit", 50000)

BankAccount.bank_name = "PNB Bank"

print(a1.__dict__)
print(a2.__dict__)
print(BankAccount.__dict__)






class Test:

    x = 10

    def __init__(self):
        self.x = 20

    def update(self):
        self.x += 5
        Test.x += 10


t1 = Test()
t2 = Test()

t1.update()

print(t1.x) # 25
print(t2.x) # 20
print(Test.x) # 20


# Tell me:
# 1. What is the output?
# 2. What are the values of t1.__dict__ and t2.__dict__?
    # t1.__dict__ values is {"x": 25} and t2.__dict__ value is 20
# 3. Why does updating self.x not update Test.x?
    # Beacuse self.x update the intance the varibale not class varibale and Test.x update the class variable







class Demo:

    x = 10

    def instance_method(self):
        self.x += 5
        print(self.x)

    @classmethod
    def class_method(cls):
        cls.x += 10
        print(cls.x)

    @staticmethod
    def static_method(a, b):
        print(a + b)


d1 = Demo()
d2 = Demo()

d1.instance_method()
d2.class_method()
Demo.static_method(5, 10)

print(d1.x) # 5
print(d2.x) # None
print(Demo.x) # 20





# Q2. Explain: What is the difference between calling d1.class_method() and Demo.class_method()?
# Here d1 calling the class_method and here class calling the class_method()

# Q3. Practical task: Create a BankAccount class with:
# - Instance method deposit(amount) that increases the account balance.
# - Instance method withdraw(amount) that decreases the balance if sufficient funds exist.
# - Class method change_bank_name(new_name).
# - Static method is_valid_amount(amount) that checks whether an amount is greater than zero.

class BankAccount:
    def deposit(self, amount):
        if(self.is_valid_amount(amount)):
                self.balance += amount
        else:
            print("Please enter a valid amount")

    def withdraw(self, amount):
        if(self.is_valid_amount(amount)):
            self.balance -= amount
        else:
            print("Please enter a valid amount")

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name

    @staticmethod
    def is_valid_amount(amount):
        if amount > 0 :
            return True
        else:
            False












# Exercise

class Demo:
    def __init__(self):
        self.x = 10
        self._y = 20
        self.__z = 30


obj = Demo()

print(obj.x) # 10
print(obj._y) # 20
print(obj.__z) # Atrribute error comes beacuse its a private member that do name mangling




# Q2. Explain: What is the difference between _salary and __salary in Python?
# _salary is protected member and __salary is a private member in python you access from outside but not-recomemded and access __salary from outside give attribute error



# Q3. Practical task:

# Create an Employee class with:
# 1. A private attribute __salary.
# 2. A constructor that initializes the salary.
# 3. A getter method get_salary().
# 4. A setter method set_salary() that only accepts salaries greater than zero.
# 5. Try setting the salary to -5000 and then 50000.


class Employee:
    def __init__(self,salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0 :
            self.__salary = salary
        else:
            print("Please enter a valid salary")
            return


e1 = Employee(100)
e1.set_salary(-5000)
e1.set_salary(50000)









# Exercise

class Product:
    def __init__(self, price):
        self.__price = price

    @property
    def price(self):
        print("Getter called")
        return self.__price

    @price.setter
    def price(self, value):
        print("Setter called")

        if value > 0:
            self.__price = value


p = Product(100) 

print(p.price) # 100

p.price = 200 

print(p.price) # 200

p.price = -50

print(p.price) #200



# Q2. Explain:
# What is the difference between these two statements?

# employee.salary
    # here we access salary using property 
# employee.salary()
    # here we calling salary method 




# Q3. Practical task:

# Create a BankAccount class with:
# 1. Private attribute __balance.
# 2. Constructor initializes the balance.
# 3. @property getter named balance.
# 4. @balance.setter that only accepts values greater than or equal to zero.
# 5. Try setting the balance to -5000 and then 25000.


class BankAccount:
    def __init__(self, value):
        self.__balance = value

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value >= 0:
            self.__balance = value
        else:
            print("Please enter valid value")
            return


a1 = BankAccount(100000)
print(a1.balance)

a1.balance = -5000
a1.balance  = 10000
print(a1.balance)


# Practice Exercise

class Animal:

    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


d = Dog()

d.eat() # Animal is eating
d.bark() # Dog is barking

# Write the output and explain why d.eat() works.
# beacuse they find in child class animal but not find so they find in parent ckass and display find so they execute it 




class Parent:

    def __init__(self):
        self.x = 100

    def display(self):
        print("Parent:", self.x)


class Child(Parent):

    def show(self):
        print("Child method")


obj = Child()

obj.display() # Parent: 100
obj.show() # Child method

print(obj.x) # 100




# Find mistake 

class Employee:

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)


class Developer(Employee):

    def __init__(self, name, language):
        self.language = language


dev = Developer("Harsh", "Python")

dev.display() 

# What error will occur, and why?
# Attribute error comes beacuse when we developer class object so we initialized only language and then we call display method that try to access name but name is not being initailzed so attribute error comes to fix we have initialize name also 



# Q4. Practical task
# Create two classes:

# Parent class: Person
# - Constructor accepts name and age.
# - Method introduce() prints name and age.
# Child class: Student(Person)
# - Add an attribute course.
# - Add a method study() that prints the course name.
# Create a Student object and call both inherited and child-specific methods.


class Person:
    def __init__(self, name , age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Name: ", self.name)
        print("Age: ", self.age)

class Student(Person):
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def study(self):
        print("Course Name :", self.course)

s1 = Student("Harsh", 26, "Python")

s1.introduce()
s1.study()
