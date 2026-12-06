list_1 = [20, 15, 5, 10]

list_2 = [30, 25, 35, 40]

list_3 = (list_1 + list_2)

print(dir(list_3))

list_4 = (list_1.__add__(list_2))

print(list_3)

print(list_4)

list_3.sort()

print(list_3)
