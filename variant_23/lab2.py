# Практична робота № 2. Обчислення кількох значень функцій
# Варіант 23
# Функція: y = (230x + 8) / (2x^2 + 20)
# Завдання: обчислити 7 значень функції. Значення х та крок вводяться з клавіатури.

def calculate_values():
    try:
        x = float(input("Введіть початкове значення x: "))
        step = float(input("Введіть крок: "))
    except ValueError:
        print("Помилка: введено некоректне число!")
        return
        
    results = []
    
    print("Результати обчислень:")
    print("-" * 65)
    print(f"{'№':<3} | {'x':<10} | {'Чисельник':<10} | {'Знаменник':<10} | {'y (float)':<10} | {'y (int)':<5}")
    print("-" * 65)
    
    for i in range(7):
        numerator = 230 * x + 8
        denominator = 2 * (x ** 2) + 20
        
        y_float = numerator / denominator
        y_int = int(y_float) 
        results.append(y_int)
        
        print(f"{i+1:<3} | {x:<10.2f} | {numerator:<10.2f} | {denominator:<10.2f} | {y_float:<10.4f} | {y_int:<5}")
        x += step

    print("-" * 65)
    print(f"Масив результатів у пам'яті: {results}")


calculate_values()
