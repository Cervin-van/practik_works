# Практична робота № 6. Умовні переходи FPU
# Варіант 23. Визначити номер (n) елемента прогресії a_n = 2.5n^2 + 7.3n - 25, 
# при якому сума елементів прогресії перевищить 800.

def find_n():  
    total_sum = 0
    n = 1
    while True:
        a_n = 2.5 * n**2 + 7.3 * n - 25
        total_sum += a_n
        if total_sum > 800:
            print(f"n = {n}, total_sum = {total_sum}")
            break
        n += 1
    
find_n()