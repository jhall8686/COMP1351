from random import randint
from random import seed
seed(23)
a_list = []
for row in range(10):
    a_list.append([])
    for col in range(5):
        a_list[row].append(randint(10, 90))

total = 0
for i in a_list:
    for j in i:
        total += j

print(total)