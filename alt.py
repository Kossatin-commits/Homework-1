
number = int(input("Введите номер билета: "))

# Перевожу число в строку для удобства разделения
num_str = str(number)

# Получаю первые три цифры и последние три цифры
first_half = num_str[:3]
second_half = num_str[-3:]

# Преобразую каждую цифру обратно в целые числа и вычисляю сумму половинок
sum_first_half = sum(map(int, first_half))
sum_second_half = sum(map(int, second_half))

# Проверяю условие счастья билета
if sum_first_half == sum_second_half:
    print("Счастливый билет")
else:
    print("Несчастливый билет")
