import random
n = int(input("Сколько чисел: "))
arr = [random.randint(1, 100) for _ in range(n)]
print(arr)

k = 0
for x in arr:
    if x % 3 == 0:
        k += 1
print("Делится на 3:", k)

s = 0
m = 0
for x in arr:
    if x % 2 == 0:
        s += x
        m += 1
if m > 0:
    print("Среднее чётных:", s / m)
else:
    print("Нет чётных чисел")
    