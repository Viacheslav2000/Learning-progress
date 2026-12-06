new_set = {1, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50}

new_set.add(55)

second_set = {5, 10, 15, 33, 46, 89, 11, 17, 22, 29, 35}
# third_set = new_set.intersection(second_set)


third_set = (new_set & second_set)

list_of_third_set = list(third_set)

list_of_third_set.sort()

print(list_of_third_set)
