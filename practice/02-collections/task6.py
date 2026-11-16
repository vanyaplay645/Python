# 3.1.6
second_names = [str(input("Введите фамилию 1: ")), str(input("Введите фамилию 2: ")), str(input("Введите фамилию 3: ")), str(input("Введите фамилию 4: ")), ]
name_first = second_names[0]
name_last = second_names[3]
second_names[0] = name_last
second_names[3] = name_first
print(second_names)