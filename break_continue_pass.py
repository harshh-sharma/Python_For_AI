# break pass continue

for i in range(1, 6):
    if i == 4:
        break
    print(i) # 1 2 3 



for i in range(1, 6):
    if i == 4:
        continue
    print(i) # 1 2 3 5



for i in range(1, 6):
    if i == 4:
        pass
    print(i) # 1 2 3 4 5



# Q4. Coding challenge

# Print numbers from 1 to 20, but:
# - Skip numbers divisible by 3.
# - Stop the loop completely when the number reaches 15.
# Use both continue and break.


for i in range(1, 21):
    if i == 15:
        break
    elif  i % 3 == 0:
        continue
    else:
        print(i)



for i in range(1, 4):
    for j in range(1, 3):
        print("*", end=" ")
    print()


# * *
# * *
# * *

for i in range(1, 4):
    for j in range(1, 4):
        print(i + j, end=" ")
    print()

# 2 3 4
# 3 4 5
# 4 5 6



# *
# * *
# * * *
# * * * *
# * * * * *

for i in range(1,6):
    for j in range(0, i):
        print("*", end = " ")
    print()




# 1  2  3  4  5
# 2  4  6  8  10
# 3  6  9  12 15
# 4  8  12 16 20
# 5  10 15 20 25

for i in range(1, 6):
    for j in range(1 , 6):
        print(i*j, end=" ")
    print()