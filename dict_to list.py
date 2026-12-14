def filter_list(list_to_filter, value_type):
    filtered_list = []
    for element in list_to_filter:
        if type(element) is value_type:
            filtered_list.append(element)
    return (filtered_list)


print(filter_list([22, True, 'Hello', 4.4], int))
print(filter_list([22, True, 'Hello', 4.4], str))
print(filter_list([22, True, 'Hello', 4.4], bool))
