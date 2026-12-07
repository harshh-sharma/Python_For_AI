# # Datatype in python

# 1. Identify the data types of these values.

# Python code
a = 100 # int
b = 10.5 # float
c = 'Python' # str
d = True # bool
e = None #None


print(type(a),type(b), type(c),type(d),type(e))



# 2. Predict the output before executing.

# Python code
a = 10
b = 3
print(a / b) #3.33
print(a // b) # 3
print(a % b) # 1
print(a ** b) # 1000



# 3. Explain the output.

# Python code
x = 10
print(type(x)) # <class 'int' >
x = 10.5 
print(type(x)) # <class 'float'>
x = 'Hello' 
print(type(x))  # <class 'str' >



# 4. Find the mistake and explain why it happens.

# Python code
name = 'Python'
# name[0] = 'J'
print(name)

# Error comes we assigning value to string object beacuse string immutable in nature


value = 25.5
if(isinstance(value,int)):
    print("Integer type instance")
elif(isinstance(value,float)):
    print("Float type instance")
else:
    print("string type instance")
