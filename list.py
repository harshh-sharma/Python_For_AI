# List in Python

numbers = [10, 20, 30, 40, 50, 60]

print(numbers[2]) # 30
print(numbers[-2]) # 50
print(numbers[1:4]) # [20, 30, 40]
print(numbers[:3]) # [10 , 20, 30]
print(numbers[::2]) # [10, 30, 50]
print(numbers[::-1]) # [60, 50, 40, 30, 20, 10]
print(numbers[-4:-1]) # [50, 40, 30]


# Also explain these three questions:
# 1. What is the difference between indexing and slicing?
   # indexing is way to access element and slicing allows you extract portion from array and return new array

# 2. Why doesn't numbers[1:4] include index 4?
   # beaucse 4 is stop and that is excluded

# 3. What happens when you access numbers[10]?
    # IndexError comes


numbers = [10, 20, 30]

numbers.append([40, 50])
print(numbers) # [10, 20, 30, 40, 50]

numbers.extend([60, 70])
print(numbers)  # [10,20, 30, 40, 50, 60, 70 ]

numbers.insert(1, 100) 
print(numbers) # [10, 100, 30, 40, 50, 60, 70]

numbers.remove(30)
print(numbers) # [10, 20, 40, 50, 60, 70]

result = numbers.pop() 
print(result) # 70
print(numbers) # [10, 20, 30, 40, 50, 60]

# Important question: What is the difference between append([40, 50]) and extend([40, 50])?
# append -> add element in the last
# extend -> also add element in last but it is iterable 


# output
numbers = [40, 10, 30, 20, 10, 50]

print(numbers.index(10)) # 1
print(numbers.count(10)) # 2

numbers.sort() 
print(numbers) # [10, 10, 20, 30, 40, 50]

numbers.reverse()
print(numbers) # [50, 40, 30, 20, 10, 10]

result = numbers.sort() 
print(result) # [10, 10, 20, 30, 40, 50]


# Also explain:
# 1. Difference between sort() and sorted().
    # sort() method sort the original list and sorted() method return new list of sorted element
# 2. Difference between reverse() and [::-1].
    # both do reverse the list but first reverse() changes in original list and second using slicing they return new array not change the original array
# 3. Why does sort() return None?
    # beacuse they do change in original and returns none



# Exercise 1 — Predict the output
a = [10, 20, 30]
b = [40, 50]

print(a + b) # [10, 20, 30, 40, 50]
print(a * 2) # [10, 20, 30, 10, 20, 30]
print(20 in a) # True
print(100 not in b) # True


# Exercise 2 — Nested lists
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0][1]) # 2
print(matrix[1][0]) # 4
print(matrix[2][2]) # 9


# Exercise 3 — Coding

# Create a list of five numbers and:
# 1. Combine it with another list.
# 2. Find the maximum and minimum values.
# 3. Check whether a particular number exists.
# 4. Print the list in reverse without modifying the original.

numbers = [10, 20, 30, 40, 50]
arr = [10, 20]

new_list = numbers + arr

min , max = 0, 0

def max(lists):
    max_element = float('-inf')
    for i in lists:
        if i > max_element:
            max_element = i
    return max_element

def min(lists):
    min_element = float('inf')
    for i in lists:
        if min_element > i:
            min_element = i
    return min_element

print(max(new_list))
print(min(new_list))

print(10 in new_list)

print(new_list[::-1])
    

# Question 1
# Predict the output.
numbers = [10, 20, 30]

a, b, c = numbers

print(a + c) # 40

# Ques - 2
numbers = [1, 2, 3, 4, 5]

a, *b, c = numbers

print(a) # 1
print(b) # [2,3,4]
print(c) # 5

# Ques - 3
numbers = [10, 20, 30, 40, 50, 60]

first, *middle, last = numbers

print(len(middle)) # 4
print(sum(middle)) # 140



# Question 4 — Coding

# Write a program that:
# 1. Creates a list containing five numbers.
# 2. Extracts the first element into first.
# 3. Extracts the last element into last.
# 4. Stores all remaining elements in middle.
# 5. Prints all three variables.

numbers = [10, 20, 30, 40, 50]
first, *middle, last = numbers

print(first)
print(middle)
print(last)




a = [1, 2, 3]
b = a.copy()

b[1] = 100

print(a) # [1, 2, 3]
print(b) # [1, 100, 3]
print(a is b) # False

a = [[1, 2], [3, 4]]
b = a.copy()

b[1].append(5) 

print(a) #[[1,2], [3,4, 5]]
print(b)  #[[1,2], [3,4, 5]]


import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a) 

b[0].append(100) 

print(a) # [[1,2], [3, 4]]
print(b)  # [[1,2,100], [3, 4]]


# Practice questions
# Question 1: Which operation is generally faster for a Python list containing many elements?
# - A. numbers[500]
# - B. 500 in numbers

# a


# Question 2: Why is numbers.pop(0) O(n), while numbers.pop() is O(1)?
# numbers.pop(0) have to shifting while numbers.pop() just remove from end

# Question 3: Suppose you need to add 10,000 elements to the end of an empty list. Which is generally better?

# # A
# for i in range(10000):
#     numbers.append(i)


# # B
# for i in range(10000):
#     numbers.insert(0, i)

# B beacuse they know index along with value to put


# Question 1 — Shared references

a = [1, 2, 3]
b = a

b.append(4)

print(a) # [1,2,3,4]

# Question 2 — Repeated nested lists
matrix = [[0] * 3] * 3

matrix[0][0] = 100

print(matrix)  [[100, 0, 0], [0, 0, 0], [0,0,0]]


# Question 3 — Modifying during iteration


numbers = [1, 2, 3, 4, 5]

for number in numbers:
    if number % 2 == 0:
        numbers.remove(number) 

print(numbers) # [1, 3, 5]