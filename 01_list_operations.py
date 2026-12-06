neu_list = [1, True, 3.14, "Hello", None]

neu_list.pop(2)  # This will remove the element at index 2, which is 3.14
# This will print the length of the list after the pop operation

print(len(neu_list))

neu_list.reverse()  # This will reverse the order of the elements in the list

list_2 = [7, False]

neu_list.extend(list_2)  # This will add the elements of list_2 to neu_list

print(neu_list)  # This will print the extended list
