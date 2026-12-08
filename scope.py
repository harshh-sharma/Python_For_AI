# Scope in python

x = 100

def test():
    x = 50
    print(x) # 50

test()
print(x) # 100


name = "Harsh"

def greet():
    print(name) # Harsh

greet()


count = 10

def update():
    # count = count + 1 # here the find local variable count but not finding so give error
    print(count)

update()



x = 10

def test():
    global x
    x = 50

test() 
print(x) # 50


# Q5. Practical coding

# Create a global variable:
# balance = 1000



# Create two functions:
# - deposit(amount) – increases the global balance.
# - withdraw(amount) – decreases the global balance.
# Call both functions and print the updated balance.

balance = 1000


def deposit(amount):
    global balance
    balance += amount

def withdraw(amount):
    global balance
    if amount > balance:
        return -1
    balance -= amount

deposit(500)
withdraw(2000)

print(balance)