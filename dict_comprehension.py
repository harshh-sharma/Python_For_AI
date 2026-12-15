# dict comprehension
# Q1. Create a dictionary of numbers and their cubes.
numbers = [1, 2, 3, 4, 5]

# Expected:
# {1: 1, 2: 8, 3: 27, 4: 64, 5: 125}

cubes = {number: number ** 3 for number in numbers}
print(cubes)

# Q2. Create a dictionary containing only numbers greater than 10, with their squares.
numbers = [5, 10, 15, 20, 25, 30]

# Expected:
# {15: 225, 20: 400, 25: 625, 30: 900}

squares = {
    number : number ** 2
    for number in numbers
    if number > 10 
}

print(squares)


# Q3. Create a dictionary where names are keys and their lengths are values.
names = ["harsh", "amit", "rahul", "priya"]

# Expected:
# {'harsh': 5, 'amit': 4, 'rahul': 5, 'priya': 5}

names = {name: len(name) for name in names}
print(names)



# Q4. Convert all dictionary values to uppercase.
students = {
    "student1": "rahul",
    "student2": "amit",
    "student3": "priya"
}

# Expected:
# {
#   'student1': 'RAHUL',
#   'student2': 'AMIT',
#   'student3': 'PRIYA'
# }
upper_case = {key: value.upper() for key, value in students.items()}
print(upper_case)


# Q5. Conceptual question: What is the difference between filtering with if and using if-else inside a dictionary comprehension?
# we use if for filterinng suppose i want to filter even number so i use filtering and if i want filterout some condition base like i want to filter out elements that have greater then 10 and who gretaer 10 then i make it square other wise do assign as value 



# Your next exercise: Create a new dictionary from products where:
# - All product names become uppercase.
# - Every price increases by 10%.
# - The original dictionary must remain unchanged.

products = {
    "laptop": 50000,
    "mobile": 20000,
    "tablet": 15000
}

updated_products = {
    product.upper(): price + (price * 10//100)
    for product, price in products.items()
}

print(updated_products)




# subjects = ["Python", "Java", "C++", "React"]
# marks = [90, 85, 75, 95]


subjects = ["Python", "Java", "C++", "React"]
marks = [90, 85, 75, 95]

subjects_with_marks = {
    subject: mark
    for subject, mark in zip(subjects, marks)
}

print(subjects_with_marks)
# Also, try to explain what happens if subjects contains four elements but marks contains only three.
# if subjects contains four elements but marks contain three so dictinary built using three element beacuse comprehension end when shorted iterable exhausted means marks 




matrix = [
    [10, 20],
    [30, 40],
    [50, 60]
]

new_dict = {
    index : max(values)
    for index, values in enumerate(matrix)
}

print(new_dict)





numbers = [1, 2, 3, 1, 2, 4]

result = {
    number % 3: number
    for number in numbers
}

print(result) # { 3: 2 , 1: 4}


names = ["Harsh", "HARSH", "Rahul", "RAHUL"]

result = {
    name.lower(): name.upper()
    for name in names
}

print(result) # {harsh: "HARSH", rahul: "RAHUL"}


# Q3. Conceptual: If two dictionary keys are equal, can they exist as separate keys in the same dictionary? What happens when we assign a new value to an existing key?
# if two keys are equal, no they not separate keys in the same dictionary and when assign new new value so they over write it




data = {
    "Python": 1,
    "Java": 2,
    "React": 3
}

reverse = {
    value:key
    for value , key in data.items()
}

print(reverse)


numbers = [1, 2, 1, 3, 2, 1, 4, 3]

freq = {}
frequency = {
    i : freq.get(i) + 1 if (freq.get(i, 0)) else 1
    for i in numbers
}

print(frequency)



names = ["Harsh", "Amit", "Rahul"]

new_dict = {
    name : {
        len(name): name.upper()
    }
    for name in names
}

print(new_dict)


prices = {
    "laptop": 50000,
    "mobile": 20000,
    "tablet": 15000,
    "keyboard": 2000
}

updated_products = {
    key: value + (value * 10/100)
    for key, value in prices.items()
    if (value + (value * 10/100))> 16000
}

print(updated_products)