def pascal(n): 
    if n == 1: 
        return [[1]] # первый уровень
    triangle = pascal(n - 1) # вызов себя
    last_row = triangle[-1] # последняя строка
    new_row = [1] # начало строки
    for i in range(len(last_row) - 1): # перебор пар
        new_row.append(last_row[i] + last_row[i + 1]) # сумма двух сверху
    new_row.append(1) # конец строки
    triangle.append(new_row) # добавляем строку
    return triangle # готовый треугольник

n = int(input("Введите количество уровней (от 1 до 20)")) 
if n < 1 or n > 20: # неверное число
    print("Ошибка:") 
else: # иначе
    triangle = pascal(n) # строим треугольник
    print("Треугольник :") # заголовок
    for row in triangle: # перебор строк
        print(row) 