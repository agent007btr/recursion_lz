def convert(number, base): 
    digits = "0123456789ABCDEF" # все цифры
    if number < base: # крайний случай
        return digits[number] # одна цифра
    return convert(number // base, base) + digits[number % base] # вызов себя
print("Программа переводит число в систему счисления от 2 до 16.") # приветствие
number = int(input("Введите целое число (0 или больше): ")) # ввод числа
base = int(input("Введите основание (от 2 до 16): ")) # ввод основания

if number < 0: # число отрицательное
    print("Ошибка: число должно быть неотрицательным.") # сообщение
elif base < 2 or base > 16: # неверное основание
    print("Ошибка: основание от 2 до 16.") # сообщение
else: # иначе
    print("Результат:", convert(number, base)) # вывод ответа