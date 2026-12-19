# ДЗ 14, задача 7 «Пустые позиции на складе» (средняя)
# Задачник, задача 3.14.7: https://python-theory-makarov.vercel.app/zadachnik/3-14/index.html#p7
#
# Вводятся количество позиций на складе и остаток по каждой. Позиции нумеруются с единицы. Выведите номера позиций с нулевым остатком, по одному в строке. Если таких нет, выведите Пустых позиций нет.
#
# Подсказка: Заведите переменную-флаг, которая станет True при первой найденной пустой позиции.
#
# Примеры для проверки
#
# Пример 1
# Ввод:
#   5
#   12
#   0
#   7
#   0
#   3
# Вывод:
#   2
#   4
#
# Пример 2
# Ввод:
#   3
#   4
#   5
#   6
# Вывод:
#   Пустых позиций нет
#
# Пример 3
# Ввод:
#   0
# Вывод:
#   Пустых позиций нет

# Решение

positions_count = int(input("Введите кол-во позиций: "))
positions = []
free_positions = []
temp_position = 0

for position in range(positions_count):
    temp_position = int(input(f"Введите остаток {position + 1} позиции: "))
    positions.append(temp_position)
    if temp_position == 0:
        free_positions.append(position + 1)

print(*free_positions, sep="\n") if free_positions else print("Пустых позиций нет")