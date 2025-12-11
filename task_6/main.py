import random # импортируем рандом
bigListOfNums = [] # создаем список
i = 1 # делаем переменную для цикла
while (i <= 20): # список для заполнения списка
    bigListOfNums.append([random.randint(-10,10) for num in range(4)]) # добовляем подсписак в списак
    i += 1 # увеличиваем переменную
    
uniqueBigListOfNums = sorted(set(tuple(nums) for nums in bigListOfNums)) # создаем отсортированный список кортежей
i = 1 # создаем переменую
print("Уникальные комбинации из рандомных значеней от-10 до 10 в виде списка кортежей") # выводим информацию
for sublist in uniqueBigListOfNums: # делаем цикл по списку
    print(f'{i}. {sublist}') # выводим подсписак
    i += 1 # увеличиваем переменную
num = int(input("Введите любое число ")) # просим ввести число
SortUniqueBigListOfNums = [] # делаем сортированный списак
for sublist in uniqueBigListOfNums: # делаем циксл по списку
    if(sum(sublist) < num): # проверяем какая сумма подлистов меньши введеного числа
        SortUniqueBigListOfNums.append(sublist) #добовляем список

index = 1 # создаем переменную
print("количество пар, чья сумма меньше заданного значения") # выводим информацию
for sublist in SortUniqueBigListOfNums: # делаем цикл по списку
    print(f'{index}. {sublist}') # выводис подсписок
    index += 1 # увеличиваем переменую на 1