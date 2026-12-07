# Conditional Statement in Py
# Practice 2: Write the programs
# 1. Check whether a number is positive, negative, or zero.
# 2. Check whether a number is divisible by both 3 and 5.
# 3. Take age as input and classify:
#    - Below 13: Child
#    - 13–19: Teenager
#    - 20–59: Adult
#    - 60 or above: Senior citizen
# 4. Build a simple login program that checks username and password.

number = 10
if number == 0:
    print("Number is zero")
elif number > 0:
    print("Number is positive")
else:
    print("Number is negative")


if number % 3 and number % 5:
    print("Number is divisible by both")
else:
    print("Not divisible by both")


try:
    age = int(input("Enter an Age: "))
    if age < 13:
        print("Child")
    elif(age >= 13 and age <= 19):
        print("Teenager")
    elif(age >=20 and age <= 59):
        print("Adult")
    else:
        print("Senior citizen")
except ValueError:
    print("Enter a valid age number")


username = input("Enter your username: ")
password = input("Enter your password: ")

if username and password:
    print("You are allowed to login")
else:
    print("You are not allowed to login")





# 3. Your next assessment
# Before moving to loops, I want to strengthen your conditional logic.

# Question 1: Predict the output
x = 15

if x > 10:
    print("A")

elif x > 5:
    print("B")

if x > 12:
    print("C")
else:
    print("D")

# A C



# Question 2: Find the logical mistake
marks = 95

if marks >= 60:
    print("Pass")
elif marks >= 90:
    print("Excellent")
else:
    print("Fail")

# 95 is greater then 60 as well as 90 , so in that case first condition evaluate to true so they printed pass but here the code has issue we have to put excellent conditon first then pass



# Why does this program never print "Excellent" for marks of 90 or more? Correct it.

if marks >= 90:
    print("Excellent")
elif marks >= 60:
    print("Pass")
else:
    print("Fail")

# Question 3: Write a program

# Take three numbers as input and print the largest number. Do not use Python's built-in max() function.
first = int(input("Enter First Number: "))
second = int(input("Enter second Number: "))
third = int(input("Enter third Number: "))

if first > second:
    if first > third:
        print(first, " is greater")
    else:
        print(third," is greater")
else:
    if second > third:
        print(second," is greater")
    else:
        print(third, " is greater")

# Question 4: Write a program

# Create a simple electricity bill calculator:
# - First 100 units: ₹5 per unit
# - Next 100 units: ₹7 per unit
# - Above 200 units: ₹10 per unit
# Calculate the bill using slab-wise pricing.

# For example, 250 units:
# - First 100 = ₹500
# - Next 100 = ₹700
# - Remaining 50 = ₹500
# - Total = ₹1,700
# Once you complete these, we'll close conditional statements and move to loops.

units = int(input("Enter electricity units: "))

total = 0

if units < 0:
    print("Invalid units")

elif units <= 100:
    total = units * 5

elif units <= 200:
    total = (100 * 5) + (units - 100) * 7

else:
    total = (100 * 5) + (100 * 7) + (units - 200) * 10

if units >= 0:
    print("Total electricity bill:", total)