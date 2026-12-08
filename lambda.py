# Lambda Function
calculate = lambda a, b: a - b
print(calculate(20, 5))  # 15

# Q2. Write a lambda function to calculate the square of a number.

square = lambda n : n * n
print(square(5))


# Q3. Write a lambda function that checks whether a number is positive or negative.
positive = lambda n : "Positive" if n >= 0 else "Negative"
print(positive(10)) 
print(positive(-5))


# Q4. Write a lambda function that returns the greater of two numbers.
greaterNumber = lambda x, y: f"{x} is greater" if x > y else f"{y} is greater"

print(greaterNumber(5, 10))

greater_number = lambda x, y: (
    "Equal" if x == y else
    f"{x} is greater" if x > y else
    f"{y} is greater"
)