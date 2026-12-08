numbers = [10, 15, 20, 25, 30]

result = filter(lambda n: n > 20, numbers)

print(list(result)) # [25, 30]


# filter even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

result = filter(lambda n: n % 2 == 0, numbers)
print(list(result))


# Q3. Filter names starting with "A".
names = ["Amit", "Rahul", "Ankit", "Harsh", "Akash"]

result = filter(lambda str: str.startswith("A"), names)
print(list(result))


# Q4. Filter numbers greater than 50.
numbers = [20, 60, 45, 80, 10, 90]

result = filter(lambda x: x > 50, numbers)
print(list(result))