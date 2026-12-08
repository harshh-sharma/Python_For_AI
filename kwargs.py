# **kwargs

def display(**kwargs):
    print(kwargs)

display(name="Harsh", age=26) # {name:"Harsh", age: 26}
display(city="Indore") # {city:"Indore"}
display() # {}



def display(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

display(name="Harsh", role="Developer") # name "Harsh" role "Developer"




def test(a, *args, **kwargs):
    print(a)
    print(args)
    print(kwargs)

test(10, 20, 30, name="Harsh", age=26) # 10 (20, 30) {name :"Harsh", age: 26}



# Q4. Coding exercise
# Create a function named create_profile(**kwargs) that prints all the supplied profile information.

def create_profile(**kwargs):
    print(kwargs)

create_profile(
    name="Harsh",
    age=26,
    city="Indore",
    role="Full Stack Developer"
)


# Q5. Practical challenge

# Create a function named calculate_total(*args, **kwargs):
# - *args receives product prices.
# - **kwargs receives additional information such as tax and discount.
# - Calculate the sum of product prices.
# - Add tax percentage.
# - Subtract discount percentage.
# - Return the final amount.

def calculate_total(*args, **kwargs):
    total_price = 0

    for price in args:
        total_price += price

    tax = kwargs["tax"]
    discount = kwargs["discount"]

    tax_amount = total_price * tax / 100
    discount_amount = total_price * discount / 100

    final_amount = total_price + tax_amount - discount_amount

    return final_amount


print(calculate_total(100, 200, 300, tax=18, discount=10))
