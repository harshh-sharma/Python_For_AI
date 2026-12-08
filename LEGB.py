x = 100

def outer():
    x = 50

    def inner():
        x = 10
        print(x) # 10

    inner()
    print(x) #50

outer()
print(x) #100




def outer():
    message = "Python"

    def inner():
        print(message) # Python

    inner() 

outer()




value = 100

def outer():
    def inner():
        print(value) # 100

    inner()

outer()



numbers = [10, 20, 30, 40]

def calculate():
    print(len(numbers)) # 4

calculate()




# Q5. Practical challenge

# Create three nested functions:
# - main() defines company = "OpenAI".
# - department() defines team = "Engineering".
# - employee() prints both company and team.
# Call employee() through the outer functions.






def main():
    company = "OpenAI"

    def department():
        team = "Engineering"
        def employee():
            print(company, team)
        employee()
    department()

main()
