# Практична робота № 7. Логарифмічні та показникові функції FPU
# Варіант 23. Обчислити 7 значень функції y = 2 ln ctg x - 10.5
# x змінюється в градусах від 12 із кроком 10.

import math

def calculate_log_function():
    x_deg = 12
    step = 10
    
    print(f"{'x':<5} | {'y':<10}")
    print("-" * 20)
    
    for _ in range(7):
        x_rad = math.radians(x_deg)
        
        try:
            tan_x = math.tan(x_rad)
            if tan_x == 0:
                print(f"{x_deg:<5} | Error (tan x = 0)")
            else:
                ctg_x = 1 / tan_x
                if ctg_x <= 0:
                    print(f"{x_deg:<5} | Error (ctg x <= 0)")
                else:
                    y = 2 * math.log(ctg_x) - 10.5
                    print(f"{x_deg:<5} | {y:.4f}")
        except:
            print(f"{x_deg:<5} | Error")
            
        x_deg += step

calculate_log_function()
