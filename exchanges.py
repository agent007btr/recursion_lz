def per(items): 
    if len(items) <= 1: # крайний случай
        return [items] # один вариант
    result = [] # пустой ответ
    for i in range(len(items)): # перебор элементов
        rest = [] # пустой остаток
        for j in range(len(items)): # перебор снова
            if j != i: # кроме i-го
                rest.append(items[j]) # добавляем элемент
        for p in per(rest): # вызов себя
            result.append([items[i]] + p) # новый вариант
    return result # все варианты
n = int(input("Сколько чисел будет")) # ввод количества
items = [] # пустой список
for i in range(n): # повтор n раз
    number = int(input("Введите число")) # ввод числа
    items.append(number) # добавляем число
result = per(items) # считаем перестановки
print("Все перестановки:") 
for p in result: # перебор вариантов
    print(p) 