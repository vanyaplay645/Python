# ДЗ 12, задача 7 «Равны и одинаковы» (средняя)
# Задачник, задача 3.12.7: https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p7
#
# Вводятся количество чисел, сами числа и ещё одно, новое число. Создайте список a из первых чисел, список b = a.copy() и c = a. Выведите три строки: a == b: …, a is b: …, a is c: …. Затем добавьте новое число в список через имя c и выведите списки a и b и снова a == b: ….
#
# Подсказка: is проверяет, что это один и тот же объект. Равное содержимое проверяет ==. Имена a и c ведут к одному списку.
#
# Примеры для проверки
#
# Пример 1
# Ввод:
#   3
#   1
#   2
#   3
#   4
# Вывод:
#   a == b: True
#   a is b: False
#   a is c: True
#   a: [1, 2, 3, 4]
#   b: [1, 2, 3]
#   a == b: False
#
# Пример 2
# Ввод:
#   0
#   7
# Вывод:
#   a == b: True
#   a is b: False
#   a is c: True
#   a: [7]
#   b: []
#   a == b: False

# Решение

nums_count = int(input("Введите кол-во чисел: "))
a = []

for num in range(nums_count):
    a.append(int(input(f"Введите число {num + 1}: ")))

b = a.copy()
c = a
new = int(input("Введите дополнительное число: "))
print(f"a == b: {a==b}\n", end="")
a.append(new)
print(f"a is b: {a is b}\na is c: {a is c}\na: {a}\nb: {b}\na == b: {a == b}")