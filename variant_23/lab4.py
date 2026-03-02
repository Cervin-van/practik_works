# Практична робота № 4. Організація циклів
# Варіант 23. У пам’яті заданий масив з 45-ти елементів. 
# Завдання: Знайти кількість елементів, які діляться на 9 націло.

import random

def count_divisible_by_9():
    array = [random.randint(1, 100) for _ in range(45)]
    
    for i in range(0, len(array), 10):
        print(array[i:i+5])
    
    count = 0
    divisible_elements = []
    
    for element in array:
        if element % 9 == 0:
            count += 1
            divisible_elements.append(element)
            
    print("\n" + "-" * 40)
    print(f"Елементи, що діляться на 9: {divisible_elements}")
    print(f"Загальна кількість таких елементів: {count}")

count_divisible_by_9()
