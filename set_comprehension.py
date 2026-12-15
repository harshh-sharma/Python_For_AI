# set comprehension

numbers = [10, 20, 10, 30, 20, 40, 50]

# Expected elements: {10, 20, 30, 40, 50}

print({num for num in numbers})



numbers = [1, 2, 3, 4, 5, 6, 7, 8]

# Expected elements: {4, 16, 36, 64}

print({number ** 2 for number in numbers})




names = ["harsh", "rahul", "amit", "ankit", "priya", "ajay"]

# Expected elements: {'h', 'r', 'a', 'p'}

print({name[0] for name in names})




names = ["rahul", "amit", "rahul", "priya", "amit"]

# Expected elements: {'RAHUL', 'AMIT', 'PRIYA'}

print({name.upper() for name in names})


# Q5. Conceptual: What's the difference between list comprehension and set comprehension?
# list comprehension uses square bracket & also duplicate values allows but set comprehension uses {} braces and duplicates values not allowed