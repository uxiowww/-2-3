n = int(input("Сколько чисел: "))
arr = [int(input()) for _ in range(n)]

for i in range(n - 1):
    if arr[i] == arr[i + 1] == 0:
        print("Есть два нуля подряд")
        break
else:
    print("Нет двух нулей подряд")
    