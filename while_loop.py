# # while loop
i = 1

while i <= 5:
    print(i * 2)
    i += 1
#     i += 1 # 2 4 6 8 10


i = 10

while i >= 1:
    print(i)
    i -= 1
#     i -= 3 # 10 7 4 1 



# # Q3. Coding
# # Print all even numbers between 1 and 20 using a while loop.
i = 1
while i <= 20:
    if i%2 == 0:
        print(i)
    i += 1

# # Q4. Coding
# # Calculate the sum of numbers from 1 to 100 using a while loop.
total ,i = 0, 1
while i <= 100:
    total += i
    i += 1
print(total)


# # Q5. Coding – Reverse a number
# # Take an integer from the user and reverse its digits using a while loop.

# # Example:
# # Input: 12345
# # Output: 54321

number = int(input("Enter a Number :"))
reverse = 0
while number:
    reverse = ((reverse*10) + (number%10))
    number //=10

print(reverse)











# Q1. Count digits

# Take a number as input and count how many digits it contains using a while loop.

# Example:
# Input: 123456
# Output: 6

number = int(input("Enter a number : "))
count = 0

while number :
    count += 1
    number //= 10

print(count)


# Q2. Sum of digits
# Input: 12345
# Output: 15
number = int(input("Enter a number : "))
total = 0

while number:
    total += number%10
    number //= 10

print(total)



# Q3. Palindrome number

# Check whether a number is a palindrome.
# Input: 121
# Output: Palindrome

number = int(input("Enter a number : "))
actualNumber = number
rev = 0

while number:
    rev = ((rev*10) + (number%10))
    number //= 10


if rev == actualNumber :
    print("Number is Palidrome")
else:
    print("Number is not Palidrome")


# Input: 123
# Output: Not palindrome


# Q4. Find the factorial using a while loop
# Input: 5
# Output: 120


number = int(input("Enter a number : "))
fact = 1

while 0 < number:
    fact *= number
    number -= 1
print(fact)