# 3.1.4
code = str(input("Введите код товара: "))

print(f"Серия: {code[0]}")
print(f"Конец: {code[(len(code) - 1)]}")
print(f"Длина: {len(code)}")