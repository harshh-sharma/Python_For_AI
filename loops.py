# Loops

# for in

for i in range(5):
    print(i * 2)  # 0 2 6 8


for i in range(10, 0, -2):
    print(i)  # 10 8 6 4 2



for i in range(1, 4):
    print("Python", i) # Python 1 Python 2 Python 3 Python 4


# Question 4 – Coding

# Write a program using a for loop to print numbers from 1 to 10.

for i in range(10):
    print(i+1)

# Question 5 – Coding
# Write a program to calculate the sum of numbers from 1 to 10 using a for loop.

sum = 0;
for i in range(1, 11):
    sum += i

print(sum)


for i in range(1, 6):
    print(i ** 2)  # 1 4 9 16 25

for i in range(10, 0, -3):
    print(i) # 10 7 4 1



# Q3. Coding – Even numbers

# Print all even numbers between 1 and 50.

for i in range(1, 51):
    if i % 2 == 0:
        print(i)



# Q4. Coding – Multiplication table

# Take a number from the user and print its multiplication table up to 10.

# Example for 5:
# 5 x 1 = 5
# 5 x 2 = 10
# ...
# 5 x 10 = 50

number = int(input("Enter a number: "))
for i in range(1,11):
    print(number, "x", i, "=" ,number * i);




# Q5. Coding – Factorial

# Take a number from the user and calculate its factorial using a for loop.

# Example:
# \[
# 5! = 5 \times 4 \times 3 \times 2 \times 1 = 120
# \]

number = int(input("Enter a number : "))
fact = 1
for i in range(number, 0, -1):
    fact *= i

print(fact)




number = int(input("Enter a number :- "))
factorial = 1

if(number <= 0):
    print("Please enter a valid number")
else:
    for i in range(1, number + 1):
        factorial = factorial * i

    print(factorial)


