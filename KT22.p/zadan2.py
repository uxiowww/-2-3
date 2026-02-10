import random

rows = int(input("Введите количество строк: "))
cols = int(input("Введите количество столбцов: "))

arr = []

for i in range(rows):
    row = [random.randint(-20, 20) for _ in range(cols)]
    arr.append(row)

min_element = min(min(row) for row in arr)
print("Минимальный элемент:", min_element)

second_row = arr[1]
print("Вторая строка:", second_row)

first_column = [row[0] for row in arr]
print("Первый столбец:", first_column)

   

   
   
   
   
   
   
   
   
   
    #20,-19,-18,-17,-16,-15,-14,-13,-12,-11,-10,-9,-8,-7,-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20