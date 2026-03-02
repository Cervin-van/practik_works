# Практична робота № 5. Обчислення значення функції з використанням FPU
# Варіант 23. Функція: y = 4000 / (2x^2 + 3.7x - 4.3)

def calculate_fpu_function():
    try:
        x = float(input("Введіть значення x: "))
        
        denominator = 2 * (x**2) + 3.7 * x - 4.3
        
        if denominator == 0:
            return print("Помилка: ділення на нуль!")
            
        y = 4000 / denominator
        
        print(f"Результат обчислення y = {y:.4f}")
        
    except ValueError:
        print("Помилка: введено некоректне число!")

calculate_fpu_function()
