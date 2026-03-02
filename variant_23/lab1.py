# Практична робота № 1. Обчислення значення функції
# Варіант 23
# Функція: y = (230x + 8) / (2x^2 + 20)
# Значення аргументу: x = 4

def calculate_function(x: int) -> int:

    numerator = 230 * x + 8
    denominator = 2 * (x ** 2) + 20
    y_float = numerator / denominator
    y_rounded = round(y_float)
    y_int = int(y_float)
    
    print(f"Розрахунок для Практичної роботи №1 (Варіант 23)")
    print("-" * 40)
    print(f"Аргумент x: {x}")
    print(f"Чисельник (230x + 8): {numerator}")
    print(f"Знаменник (2x^2 + 20): {denominator}")
    print(f"Точний результат (float): {y_float}")
    print(f"Результат, округлений арифметично: {y_rounded}")
    print(f"Результат цілочисельного ділення: {y_int}")


calculate_function(4)
