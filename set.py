# set in python

# 6. Practice exercises
# Try these before we move to adding and removing elements.

# Ques - 1
numbers = {10, 20, 10, 30, 20, 40}

print(len(numbers)) # 4
print(10 in numbers) # True
print(100 in numbers) # False

# Question 2 : Identify datatypes
a = {}
b = set()
c = {10, 20, 30}
d = set([10, 20, 20, 30])

print(type(a)) # <class'dict'>
print(type(b)) # <class 'set'>
print(type(c)) # <class 'set' >
print(type(d)) # <class 'set' >

# Question - 3
# Find the errors
numbers = {10, 20, 30}
print(numbers[0]) # error beacuse indexing not supported


# Q4. Which of these sets are valid?
a = {10, 20, 30}  # valid
b = {[10, 20], [30, 40]} # not valid beacuse set only allowed hashable values
c = {(10, 20), (30, 40)} # valid
d = {10, "Python", 20.5} # valid


# Q5. Coding exercise
# Given:

numbers = [10, 20, 10, 30, 20, 40, 50, 30]

# Write a program to:
# 1. Convert this list into a set.
# 2. Print the resulting set.
# 3. Print the number of unique elements.
# 4. Check whether 40 exists in the set.
# 5. Check whether 100 exists in the set.


set_element = set(numbers)
print(set_element)
print(len(set_element))
print(40 in set_element)
print(100 in set_element)


# Q1. Predict the output:
numbers = {10, 20, 30}

numbers.add(40) 
numbers.add(20)
 
print(numbers) # {10, 20, 30, 40} # output may vary 

# Q2. 
numbers = {10, 20}

numbers.update([20, 30, 40])

print(numbers) # {10, 20, 30, 40}

# Q3.
numbers = {10, 20, 30}
numbers.add([40, 50]) # Error comes beacuse list is unhashable

# Q4.
numbers = {10, 20}
result = numbers.add(30)

print(result) # None
print(numbers) # {10, 20,30}

# coading question
# numbers = {10, 20, 30}
# Perform these operations:
# 1. Add 40 using add().
# 2. Add 50, 60, 70 using update().
# 3. Try adding 20 again.
# 4. Print the final set.
# 5. Print its length.

numbers = {10, 20, 30}
numbers.add(40)
numbers.update(50, 40, 70)
numbers.add(20)
print(numbers)
print(len(numbers))



numbers = {10, 20, 30, 40}

numbers.remove(20)
numbers.discard(100)

print(numbers)  # {10,30,40}


numbers = {10, 20, 30}
numbers.remove(100) # errors



numbers = {10, 20, 30}
numbers.discard(100)
print(numbers) # {10, 20, 30}



numbers = {10, 20, 30}

result = numbers.pop()

print(result) 
print(numbers)

# coading example
numbers = {10, 20, 30, 40, 50}
# Perform these operations:
# 1. Remove 20 using remove().
# 2. Remove 100 using discard().
# 3. Remove one arbitrary element using pop().
# 4. Print the remaining set.
# 5. Clear the set and print it.

numbers.remove(20)
numbers.remove(100)
numbers.pop()

print(numbers)
numbers.clear()
print(numbers)




# Predict the output and explain why ?

a = {1, 2, 3, 4, 5}
b = {3, 4, 5, 6, 7}

result = a.intersection(b) # intersection return a new set of containing unique value to both set

print(result) # {3,4,5}
print(a) # {1, 2, 3, 4, 5}
print(b) # {3, 4, 5, 6, 7}




a = {1, 2, 3, 4, 5}
b = {3, 4, 5, 6, 7}

print(a - b) # {1, 2}
print(b - a) # {6, 7}
print(a.difference(b)) # {1, 2}




a = {1, 2, 3, 4, 5}
b = {3, 4, 5, 6, 7}

print(a ^ b) # {1,2,6,7}
print(a.symmetric_difference(b)) # {1, 2, 6, 7}
print(b ^ a) # {1, 2, 6, 7} output may vary 



# Predict the output
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a.update(b) 
print(a) # {1, 2, 3, 4, 5, 6}

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a.intersection_update(b)
print(a) # {3, 4}

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a.difference_update(b)
print(a) # {1, 2, 5, 6}

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a.symmetric_difference_update(b)
print(a) # {1, 2, 5, 6}


# Predict the output
numbers = {10, 20, 30, 40}

print(20 in numbers) # True
print(50 not in numbers) # True

for number in numbers:
    if number > 20:
        print(number) # we can't predict order beacuse set is unordered




# Predict the output
a = {1, 2, 3}
b = {1, 2, 3, 4, 5}
c = {1, 2, 3}

print(a.issubset(b)) # True
print(b.issuperset(a)) #True

print(a <= c) # True
print(a < c) # False

print(b > a) # True
print(b >= a) # True

print(a == c) # True

# Explain why a <= c and a < c produce different results.
# beacuse a <= c check whether a subset of c or not and a < c checks whether they are unequal or not 


# Predict the output
a = frozenset([10, 20, 30, 20])
b = frozenset([30, 40, 50])

print(len(a)) # 3
print(a | b) # {10, 20, 30, 40, 50}
print(a & b) # {30}
print(a - b) # [10, 20]

print(a.issubset(b)) # False

a.add(60) # Error comes beacuse a is frozenset


# Also answer these two questions:
# 1. Why does a.add(60) cause an error?
    # Error comes beacuse a is frozenset
# 2. Why can a frozenset be used as a dictionary key, but a normal set cannot?
    # beacuse frozenset is immutable , so that why hashable also so beacuse of this they used a key of dictionary but normal set can't beacuse they are multable and unhashable


# Predict the output
a = {10, 20, 30, 40}
b = {30, 40, 50, 60}

print(a | b) # {10, 20, 30, 40, 50, 60}
print(a & b) # {30, 40}
print(a - b) # {10, 20}
print(a ^ b) # {10, 20 , 50, 60}

# Q2. Explain the difference between:
# - add() and update()
     # add() add element in the set but if you add([1,2]) they gives error beacuse list is mutable and in update take iterable and aa in set one by one
# - remove() and discard()
    # remove() the element from set if element they gives error and discard also remove element and if element not found they not give error 
# - union() and update()
    # union return new set but update change on existing set


a = {10, 20, 30}
b = a

b.add(40)

print(a) # {10, 20, 30, 40}
print(b) # {10, 20, 30, 40}
print(a is b) # True




a = [10, 20] # No beacuse is unhashable
b = (10, 20)  # Yes beacuse is hashable this time
c = {10, 20} # No beacuse it mutable
d = frozenset([10, 20]) # Yes beacuse it is hashable
e = (10, [20, 30]) # No beacuse they contain list that is hashable




# write a program :-
# list1 = [10, 20, 30, 40, 50]
# list2 = [30, 40, 50, 60, 70]
# Print:
# 1. All unique elements from both lists.
# 2. Common elements.
# 3. Elements only in the first list.
# 4. Elements only in the second list.

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

list1 = set(list1)
list2 = set(list2)

print(list1 | list2)
print(list1 & list2)
print(list1 - list2)
print(list2 - list1)