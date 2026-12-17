# Strings in python

a = "Python"
b = 'Python'
c = """Python"""

print(type(a)) # <class 'str'>
print(type(b)) # <class 'str'>
print(type(c))# <class 'str'>
print(a == b == c) # True


message = "Hello\nWorld\tPython"
print(message) 
# Hello
# World   Python



a = "C:\new_folder" # here we escape sequence
b = r"C:\new_folder" # here we use raw string 

print(a) 
print(b)



# a = 'I'm learning Python' # invalid
b = "I'm learning Python"  # valid
c = '''I'm learning Python''' # valid



# Hello Harsh,
# Welcome to Python.
# Let's start learning!

message = """Hello Harsh,
Welcome to Python.
Let's start learning!

"""




word = "PROGRAMMING"

print(word[0]) # P
print(word[4]) # R
print(word[-1]) # G
print(word[-4]) # M



text = "PYTHON"

print(text[1]) # Y
print(text[-2]) # O
print(text[6]) # Cause range error 



# Q3. Write a program that accepts a word from the user and prints:
# - First character
# - Last character
# - Second character
# - Second-last character

word = input("Enter a word ")
print(word[0], word[len(word - 1)], word[1], word[-2])





text = "PROGRAMMING"

print(text[0:4]) # "PROG"
print(text[3:7]) # "GRAM"
print(text[:5]) # # PROGR
print(text[5:]) # AMMING


# predict the output
text = "PYTHON"

print(text[::2]) # PTO
print(text[1::2]) # YHN
print(text[::-1]) # NOHTPY
print(text[-5:-2]) # YTH


# Q3. Write a program to reverse a string using slicing.
print(text[::-1])

# Q4. Write a program to extract the middle three characters from:
text = "PROGRAMMING"
print(text[4:7])



a = "hello"
b = a

a = a.upper() 

print(a) # HELLO
print(b) #hello
print(a is b) # False


text = "Python"
text[0] = "J" # typeerror comes


text = "hello"

new_text = text.replace("h", "H")

print(text) # hello
print(new_text) # Hello
print(text is new_text) # False




text = "hello WORLD"

print(text.upper()) # HELLO WORLD
print(text.lower()) # hello world
print(text.capitalize()) # Hello world
print(text.title()) # Hello World
print(text.swapcase()) # HELLO world


text = "   Python Programming   "

print(text.strip()) # "Pythin Programming"
print(text.lstrip()) # "Python Programming   "
print(text.rstrip()) # "  Python Programming"
print(text.find("Programming")) # 7
print(text.find("Java")) # - 1


text = "banana"

print(text.count("a")) # 3
print(text.count("an")) # 2
print(text.count("ana")) #
print(text.index("z")) # Value error

# Q4. Write a program that accepts a name from the user, removes extra whitespace from both ends, and prints the name in title case.

name = input("Enter you name: ")
name = name.strip()
print(name.title())






text = "Python Programming"

print(text.startswith("Python")) # True
print(text.endswith("ing")) # True
print(text.replace("Python", "Java")) #Java Programming
print(text.replace("m", "M", 2)) # Python PrograMMing


text = "apple,banana,mango,orange"

print(text.split(",")) # ['apple', 'banana', 'mango', 'orange']
print(text.split(",", 2)) # ['apple', 'banana', "mango,orange"]



words = ["I", "love", "Python"]

print(" ".join(words)) # "I love Python"
print("-".join(words)) # "I-love-Python"
print("".join(words)) # "IlovePython"



# Q4. Practical task:

# Accept a sentence from the user and:
# 1. Remove leading and trailing whitespace.
# 2. Split it into words.
# 3. Print the number of words.
# 4. Join the words using -.

sentence = input("Enter a sentence : ")
sentence = sentence.strip()
words = sentence.split(" ")
print(len(words))
print("-".join(words))





print("Python123".isalpha()) #True
print("12345".isdigit()) # True
print("Python123".isalnum()) # True
print("Python 123".isalnum()) # False
print("   ".isspace()) # False



print("hello".islower()) # True
print("HELLO".isupper()) # True
print("Hello World".istitle()) # True
print("Hello123".isupper()) # False
print("123".islower()) # False


# Q3. Practical task

# Accept a string from the user and classify it:
# - If it contains only alphabets, print "Only alphabets".
# - If it contains only digits, print "Only digits".
# - If it contains both alphabets and digits, print "Alphanumeric".
# - Otherwise, print "Contains special characters or whitespace".
# Hint: Use isalpha(), isdigit(), and isalnum() with if-elif-else.

string = input("Enter a string : ")
if (string.isalpha()):
    print("Only Alphabest")
elif (string.isdigit()):
    print("Only Digit")
elif (string.isalnum()):
    print("Alphanumeric")
else:
    print("Contains special characters or whitespace")




name = "Harsh"
age = 26
salary = 45000.567

print(f"My name is {name}") # My name is Harsh
print(f"I am {age} years old") # I am 26 years old
print(f"My salary is {salary:.2f}") # My salary is 45000.57



a = 15
b = 25

print(f"Addition: {a + b}") # Addition: 40
print(f"Multiplication: {a * b}") # Multiplication: 
print(f"Division: {a / b:.2f}") # Division: 


# **Q3. Write a program that accepts product name, price, and quantity, then prints a formatted bill containing the product name, unit price, quantity, and total amount (two decimal places).

product_name = input("Enter Product name ")
product_price = int(input("Enter Product Price "))
product_quantity = int(input("Enter Product Quantity "))

print(f"Product name: {product_name}, Product Price: {product_price} and Product quantity: {product_quantity} and total is {product_price * product_quantity : .2f}")





name = "Harsh"
age = 26

print("Name: {}, Age: {}".format(name, age)) # Name: Harsh, Age: 26
print("Age: {1}, Name: {0}".format(name, age)) # Age: 26, Name: Harsh





price = 456.789

print("Price: {:.2f}".format(price)) # Price: 456.78
print("Price: {:10.2f}".format(price)) # Price: 




# Q3. Rewrite your product bill program using str.format() instead of f-strings.

product_name = input("Enter Product Name: ")
product_price = int(input("Enter Product Price: "))
product_quantity = int(input("Enter Product Quantity: "))

total = product_price  * product_quantity

print("Product name is {} , Price is {} , Quantity is {} and total is {}".format(product_name, product_price, product_quantity, total))




name = "Harsh"
age = 26
salary = 45000.567

print("Name: %s" % name) # Name: Harsh
print("Age: %d" % age) # Age: 26
print("Salary: %.2f" % salary) # Salary: 45000.57




a = 10
b = 20

print("Sum = %d" % (a + b)) # Sum = 30
print("Average = %.2f" % ((a + b) / 2)) # Average = 15.00



# Q3. Rewrite your product bill program using % formatting.
total = product_quantity * product_price
print("Product name is %s , Product Price is %d , Product Quantity is %d and total is %d "%(product_name, product_price, product_quantity,total))




a = "Hello"
b = "World"

print(a + b) # HelloWorld
print(a + " " + b) # Hello World
print(a * 3) # HelloHelloHello
print((a + " ") * 3) # Hello Hello Hello



age = 26
result = "My age is " + age
print(result) # My age is 26


# Q3. Write a program that accepts a word and an integer n, then prints the word repeated n times, separated by spaces.

word = input("Enter a word : ")
n = int(input("Enter an Integer"))

print((word + " ") * n)





text = "Python-is-easy"

print(text.partition("-")) # ("Python", "-", "is-easy")
print(text.rpartition("-")) # ("Python-is", "-", "easy")



text = "Python Programming"

print(text.partition("Java")) # ("Python", "Programming", "")
print(text.rpartition("Python")) # ("Programming", "Python")



email = "harsh@gmail.com"
# Extract:
# - Username: harsh
# - Separator: @
# - Domain: gmail.com
# Use partition() and unpack the result into three variables

Username, Seperator , Domain = email.partition("@")



url = "https://www.example.com"

print(url.removeprefix("https://")) # www.example.com
print(url.removeprefix("http://")) #  https://www.example.com



filename = "report.pdf"

print(filename.removesuffix(".pdf")) # report 
print(filename.removesuffix(".docx")) # report.pdf


filename = "document_backup.pdf"
# Remove:
# 1. The prefix "document_".
# 2. The suffix ".pdf".

filename = filename.removeprefix("document_")
filename = filename.removesuffix(".pdf")

text = "Python"

print(text.center(10)) #     Python
print(text.center(10, "*")) # ***Python***
print(text.ljust(10, "-")) # -----Pyhton
print(text.rjust(10, "-")) # Python-----



number = "42"

print(number.zfill(5)) #00042
print("-42".zfill(6)) #00-42
print("Python".zfill(10)) # 00000000Python



# # ********** RECEIPT **********
# # Product:       Laptop
# # Price:         45000
# # Quantity:      2
# # Total:         90000
# # *****************************

print("RECEIPT".center(40, "*"))
print("Product:", "Laptop".rjust(17))
print("Price:","45000".rjust(18))
print("Quantity:","2".rjust(11))
print("Total:","90000".rjust(18))
print("".center(40, "*"))



print(ord("Z"))
print(ord("z")) 
print(ord("0"))
print(chr(100))


for i in range(97, 103):
    print(chr(i), end=" ")


# Enter character: A
# Unicode code point: 65

character = input("Enter a character ")
print(ord(character))


# Q4. Print lowercase alphabets
# You haven't attempted this one yet.

# Try it using:
# - range()
# - chr()
# - for loop
# Hint: lowercase English a starts at code point 97, and z ends at 122.

for i in range(97, 123):
    print(chr(i))





text = "HELLO"

for char in text:
    print(char, end="-")

# H-
# E-
# L-
# L-
# O-



text = "Python"

for index, char in enumerate(text, start=1):
    if index % 2 == 0:
        print(index, char) # 1 P and soon


# Q3. Write a program to print each character of a string along with its index.
for index,char in enumerate(text):
    print(index, char)


# Q4. Practical problem
# Write a program that counts how many uppercase and lowercase English letters are present in a string.

lower_case, upper_case = 0

for char in text:
    if(ord(char) >=65 and ord(char) <= 90):
        upper_case += 1
    else:
        lower_case +=1

print(lower_case, upper_case)