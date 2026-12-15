# List Comprehension

numbers = [2, 3, 4, 5, 6]

# Expected: [4, 9, 16, 25, 36]
 
squares = [number ** 2 for number in numbers]
print(squares)




names = ["harsh", "rahul", "amit", "priya"]

# Expected: ['HARSH', 'RAHUL', 'AMIT', 'PRIYA']

upper_case_name = [name.upper() for name in names]
print(upper_case_name)



numbers = [10, 20, 30, 40]

# Expected: [20, 30, 40, 50]
add_ten = [number + 10 for number in numbers]
print(add_ten)


# find even
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Expected: [2, 4, 6, 8, 10]
even = [number for number in numbers if number % 2 == 0]
print(even)


# greater then 20
numbers = [10, 25, 30, 15, 40, 5, 50]

# Expected: [25, 30, 40, 50]
greater = [num for num in numbers if num > 20]
print(greater)

# Q3. Find names starting with A
names = ["Amit", "Rahul", "Ankit", "Priya", "Ajay"]

# Expected: ['Amit', 'Ankit', 'Ajay']

with_a = [name for name in names if name.startswith("A")]
print(with_a)

# Q4. Find numbers divisible by both 3 and 5
numbers = [10, 15, 20, 30, 45, 50, 60]

# Expected: [15, 30, 45, 60]
divisible = [number for number in numbers if number % 3 == 0 and number % 5 == 0]

print(divisible)

# Q5. Conceptual: What's the difference between these two?
a = [number * 2 for number in numbers if number > 5]
# here we check whether number creater then 5 then only we store it otherwise not and that is called conditional list comprehension
b = [number * 2 if number > 5 else 0 for number in numbers]
# here we check put if else condition  before for loop  




matrix = [
    [10, 20],
    [30, 40],
    [50, 60]
]

# Expected: [10, 20, 30, 40, 50, 60]

flat = [num for row in matrix for num in row]
print(flat)


# Q2. Create a list containing squares of all numbers from a nested list:
matrix = [
    [1, 2],
    [3, 4],
    [5, 6]
]

# Expected: [1, 4, 9, 16, 25, 36]

squares = [number**2 for row in matrix for number in row ]
print(squares)



# Q3. Create a 3×3 matrix containing zeros:
# Expected:
# [[0, 0, 0],
#  [0, 0, 0],
#  [0, 0, 0]]

zeroes = [[i * 0 for i in range(3)] for i in range(3)]
print(zeroes)


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Expected: [2, 4, 6, 8]

even = [num for row in matrix for num in row if num % 2 == 0]
print(even)