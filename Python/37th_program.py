#Program to generate random number from 1 to 20 and append them to the list:

import random
random_list = []
n = int(input("Enter the number of digits:"))
for i in range(n):
    num = random.randint(1,20)
    random_list.append(num)

print("Randomized list:",random_list) 