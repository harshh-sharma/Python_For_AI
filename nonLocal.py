# nonlocal 

def outer():
    x = 10

    def inner():
        nonlocal x
        x = 50

    inner()
    print(x) #50

outer()



def counter():
    count = 0

    def increment():
        nonlocal count
        count += 1

    increment()
    increment()
    increment()

    print(count) # 3

counter()





def outer():
    def inner():
        # nonlocal x # no binding for nonlocal 'x' found
        x = 100

    inner()

outer()


# Q4. Practical coding

# Create a function make_counter():
# - Initialize count = 0.
# - Define an inner function increment().
# - Use nonlocal to increase count by one.
# - Call increment() three times.
# - Print the updated count after each call.


def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
    increment()
    print(count)
    increment()
    print(count)
    increment()
    print(count)


make_counter()
        