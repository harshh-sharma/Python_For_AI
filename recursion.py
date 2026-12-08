def test(n):
    if n == 0:
        return

    print(n)
    test(n - 1)
    print(n)

test(3)

# output
# 3
# 2
# 1
# 1
# 2
# 3



# Q2. Write a recursive function
# Create sum_numbers(n) that returns the sum of numbers from 1 to n.

def sum_number(n):
    if n == 0:
        return 0
    total = n + sum_number(n-1)
    return total

print(sum_number(5))



# Question: Write a recursive function factorial(n) that calculates the factorial of a number.

def fact(n):
    if n == 0:
        return 1
    factorial = n * fact(n - 1)
    return factorial

print(fact(5))



# Q3. Write a recursive function
# Create countdown(n) that prints numbers from n down to 1.
# Example: countdown(4)

def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n-1)

countdown(5)


# Q4. Find mistake
# def factorial(n):
#     return n * factorial(n - 1) # Infinite call happens beacuse there is no base condition to stop

# print(factorial(5))


def factorial(n):
    if n == 0:
        return 1
    fact = n * factorial(n-1)
    return fact

print(factorial(5))




# Next assement
# reverse_number(1234)
# Expected: 4321

def reverse_number(n, rev=0):
    if n == 0:
        return rev

    rev = rev * 10 + n % 10

    return reverse_number(n // 10, rev)


print(reverse_number(1234))




# sum_digits(1234)
# Expected: 10

def sum_digits(n):
    if n == 0:
        return  0
    total = n + sum_digits(n - 1)
    return total

print(sum_digits(3))





def show(n):
    if n == 0:
        return

    show(n - 1)
    print(n) 

show(4)

# 4 3 2 1



# power(2, 4)
# Expected: 16

def power(n, pow):
    if pow == 0:
        return
    total = n * pow(n , pow - 1)
    return total

print(pow(3,4))



# is_palindrome(121)
# Expected: True

# is_palindrome(123)
# Expected: False

def is_palindrome(n):
    original = n

    def reverse(num, rev=0):
        if num == 0:
            return rev

        rev = rev * 10 + num % 10
        return reverse(num // 10, rev)

    return original == reverse(n)


print(is_palindrome(121))  # True
print(is_palindrome(123))  # False
