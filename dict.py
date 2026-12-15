# dictionaries in python
student = {
    "name": "Harsh",
    "age": 26,
    "city": "Indore"
}

print(type(student)) # <class 'dict'>
print(len(student)) # 3
print(student) # {"name":"Harsh", "age": 26, "city":"Indore"}

data = {
    "a": 10,
    "b": 20,
    "a": 30,
    "c": 20
}

print(data) # {'a' : 30, 'b':20, 'c':40}
print(len(data)) # 3



a = {"name": "Harsh", "age": 26} # valid
 
b = {10: "Ten", 20: "Twenty"} # valid

c = {[10, 20]: "List"} # Innvalid

d = {(10, 20): "Tuple"} # valid

e = {True: "Yes", False: "No"} # valid

f = {{10, 20}: "Set"} # Invalid




data = {"name": "Harsh"}
data["age"] = 26 # add new key data




student = {
    "name": "Harsh",
    "age": 26,
    "city": "Indore"
}

print(student["name"]) # Harsh
print(student.get("age")) # 26
print(student.get("salary")) # None
print(student.get("salary", 50000)) #50000




student = {"name": "Harsh"}

print(student["age"])
print(student.get("age"))
# Which statement causes an error and why?
# student["age"] causes error beacuse age doesn't exist and we try to access it 


student = {"name": "Harsh"}

result = student.get("age", 25)

print(result) # 25
print(student) # {"name":"Harsh"}



employee = {
    "name": "Rahul",
    "salary": 40000,
    "department": "IT"
}

print("name" in employee) # True
print("Rahul" in employee) # False
print("Rahul" in employee.values()) # True
print("salary" not in employee) # False
print(("salary", 40000) in employee.items()) # True

# Also explain why the second and third statements produce different results.
# Beacuse in second print searches "Rahul" as a key but in third we call employee.values so they searches dfor value that's why result comes different



data = {"a": 10, "b": 20}

data["c"] = 30
data["a"] = 100

print(data) # {'a':100, 'b': 20 , 'c':30}



data = {"a": 10, "b": 20}

result = data.update({"b": 200, "c": 300})

print(result) # None
print(data) # {'a':10. 'b':200, 'c': 300}



data = {"name": "Harsh", "age": 26}

x = data.setdefault("age", 30)
y = data.setdefault("city", "Indore")

print(x) # 26
print(y) # Indore
print(data) # {'name':'Harsh', 'age': 26, 'city' : 'Indore'}



# Q4. Conceptual: What's the difference between update() and setdefault() when the key already exists?
# update() the value if key exist otherwise they add it and setdefault() set they key with value if key doesn't exist but if key exits so they not obverwrite it 



data = {"a": 10, "b": 20, "c": 30}

del data["b"]

print(data) # {'a':10, 'c': 30}



data = {"a": 10, "b": 20}

x = data.pop("a") 
y = data.pop("c", 100)

print(x) # 10
print(y) # 100
print(data) # {'b':20}


data = {"a": 10, "b": 20, "c": 30}

result = data.popitem()

print(result) # ('c', 30)
print(data) # {'a' : 10, 'b': 20}




data = {"a": 10, "b": 20}

data.clear()

print(data) # {}
print(len(data)) # 0


# Q5. Conceptual: Explain the difference between del, pop(), and popitem().
# del delete the key value pair but if key not exist they raise keyError, pop() delete key if specify they key if not so they delete last key value pair and if key doesn't exist they raise keyerror if you want to safe with error use default value so if key not exist they return default value, popitem remove last key-value pairs and return key value in tuple


data = {"a": 10, "b": 20, "c": 30}

print(list(data.keys())) # ['a', 'b', 'c']
print(list(data.values())) # [10, 20, 30]
print(list(data.items())) # [('a', 10), ('b', 20), ('c', 30)]




data = {"name": "Rahul", "age": 25}

keys = data.keys()
values = data.values()
items = data.items()

data["city"] = "Bhopal"

print(keys) # dict_keys(['name', 'age', 'city'])
print(values) # dict_values(['Rahul',25, 'Bhopal'])
print(items) # dict_items(('name','Rahul'),('age',25), ('city', 'Bhopal'))



data = {"a": 10, "b": 20}

keys = list(data.keys())

data["c"] = 30

print(keys) # ['a', 'b']
print(data.keys()) # dict_keys(['a', 'b', 'c'])


# Q4. Conceptual: Why does data.keys() reflect newly added keys, but list(data.keys()) does not?
#  Beacuse data.keys() gives dynamic view but list(data.keys()) give keys at that moment




data = {"a": 10, "b": 20, "c": 30}

for key in data:
    print(key) # a b c



data = {"a": 10, "b": 20, "c": 30}

for value in data.values():
    print(value * 2) # 20 40 60


data = {"name": "Rahul", "age": 25}

for key, value in data.items():
    print(f"{key} = {value}") # name = Rahul ,age = 25




data = {"a": 10, "b": 20, "c": 30}

for index, (key, value) in enumerate(data.items(), start=1):
    print(index, key, value) # 1 a 10   2 b 20  3 c 30






students = {
    "student1": {
        "name": "Rahul",
        "marks": 85,
        "city": "Indore"
    },
    "student2": {
        "name": "Amit",
        "marks": 90,
        "city": "Bhopal"
    }
}



# Q1. Print Rahul's name.
  # students["student1"]["name"]

# Q2. Print Amit's marks.
# students["student2"]["marks"]

# Q3. Update Rahul's marks to 95.
# students["student1"]["marks"] = 95

# Q4. Add a new field "grade": "A" to Amit.
# students['student2']["grade"] = "A"

# Q5. Add a third student:
# "student3": {
#     "name": "Priya",
#     "marks": 88,
#     "city": "Pune"
# }

students["student3"] = {
    "name": "Priya",
    "marks": 88,
    "city": "Pune"
}


# Q6. Delete Rahul's city without deleting Rahul's complete record.

del students["student1"]["city"]






students = {
    "student1": {
        "name": "Rahul",
        "marks": 85,
        "city": "Indore"
    },
    "student2": {
        "name": "Amit",
        "marks": 90,
        "city": "Bhopal"
    }
}



# Q1. Print Rahul's name.
  # students["student1"]["name"]

# Q2. Print Amit's marks.
# students["student2"]["marks"]

# Q3. Update Rahul's marks to 95.
# students["student1"]["marks"] = 95

# Q4. Add a new field "grade": "A" to Amit.
# students['student2']["grade"] = "A"

# Q5. Add a third student:
# "student3": {
#     "name": "Priya",
#     "marks": 88,
#     "city": "Pune"
# }

students["student3"] = {
    "name": "Priya",
    "marks": 88,
    "city": "Pune"
}


# Q6. Delete Rahul's city without deleting Rahul's complete record.

del students["student1"]["city"]



a = {"name": "Rahul", "age": 25}
b = a

b["age"] = 30

print(a) # {"name": "Rahul", "age": 30}
print(a is b) # True




a = {"name": "Rahul", "age": 25}
b = a.copy()

b["age"] = 30

print(a) #{"name": "Rahul", "age": 25}
print(b) # {"name": "Rahul", "age": 30}
print(a is b) # False




a = {
    "name": "Rahul",
    "marks": {"math": 80}
}

b = a.copy()

b["name"] = "Amit"
b["marks"]["math"] = 100 

print(a) # {"name": "Rahul","marks": {"math": 100}}
print(b) # # {"name": "Amit","marks": {"math": 100}}




# Q4. Conceptual: What's the difference between shallow copy and deep copy?
# shallow copy independent copy for outer keys & values but nested object still shared but deep copy completely independent copy



a = {"x": 10, "y": 20}
b = {"y": 200, "z": 300}

c = a | b

print(a) #  {"x": 10, "y": 20}
print(b) # {"y": 200, "z": 300}
print(c) #{'x':10, 'y':200, 'z':300}




a = {"x": 10, "y": 20}
b = {"y": 200, "z": 300}

result = a.update(b)

print(result) # {'x':10, 'y':200, 'c':300}
print(a) # {'x':10, 'y':200, 'z' : 300}


a = {"x": 10, "y": 20}
b = {"y": 200, "z": 300}

a |= b

print(a) # {'x':10, 'y':200 , 'z' :300}


# Q4. Conceptual: What's the difference between a | b and a |= b?
# a | b returns new dictinary annd a |= b change original dictionary you present in left side 




data = {"a": 10, "b": 20, "a": 30}

print(data) # {"a": 30, "b": 20 }
print(len(data)) # 2


data = {"name": "Rahul", "age": 25}

print("Rahul" in data) # False
print("Rahul" in data.values()) # True
print(data.get("salary", 50000)) # 50000
print(data) # {"name":"Rahul", "age": 25, "salary": 50000}


data = {"a": 10, "b": 20, "c": 30}

x = data.pop("b") 
y = data.popitem() 

print(x)  # 20
print(y) # None
print(data) #  {"a": 10}



data = {"a": 10, "b": 20}

keys = data.keys() # ['a', 'b', 'c']
data["c"] = 30 

print(list(keys)) # ['a','b','c']



a = {"x": 10, "y": 20}
b = {"y": 100, "z": 30}

c = a | b

print(a) # {"x": 10, "y": 20}
print(c) # {'x':10,'y':100, 'z':30 }


def frequency(numbers):
    freq = {}
    for i in set(numbers):
        freq[i] =  numbers.count(i)
    return freq



numbers = [1, 2, 1, 3, 2, 1, 4]
print(frequency(numbers))


students = {
    "Rahul": 85,
    "Amit": 92,
    "Priya": 88,
    "Neha": 79
}
highest_marks = float("-inf")
student_name = ""
for key, value in students.items():
    if highest_marks < value:
        highest_marks = value
        student_name = key
print(student_name, highest_marks)




# Part 3: Conceptual questions
# Q8. What is the difference between data.get("age") and data["age"] when the key doesn't exist?
# data.get return  none when not exist but data["age"] give key error

# Q9. Explain shallow copy vs deep copy in dictionaries, with an example.
# shallow copy is a independent outer copy but nested are still shared and deep copy is completed independent copy
# Q10. Why are dictionary lookups generally O(1) on average? Explain how hashing helps.
# python find hash with associated so that why they time complexity is 0(1)