set_1 = {1, 2, 3, 4, 5}
set_2 = {1, 2, 3, 4, 5}
print(set_1 == set_2)  # True, because the values are the same.

print(set_1 is set_2)  # False, because they are different objects in memory.

print(1 in set_1)  # True, because 1 is an element of set_1.

print(6 in set_1)  # False, because 6 is not an element of set_1.

print(4 not in set_1)  # False, because 4 is an element of set_1.

print(6 not in set_1)  # True, because 6 is not an element of set_1.
