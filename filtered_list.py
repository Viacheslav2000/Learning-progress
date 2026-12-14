# def filter_list(list_to_filter, value_type):
#     filtered_list = []
#     for element in list_to_filter:
#         if type(element) is value_type:
#             filtered_list.append(element)
#     return (filtered_list)


# print(filter_list([22, True, 'Hello', 4.4], int))
# print(filter_list([22, True, 'Hello', 4.4], str))
# print(filter_list([22, True, 'Hello', 4.4], bool))


def filter_list(list_to_filter, value_type):
    def check_element_type(elem):
        return isinstance(elem, value_type)
    return list(filter)(check_element_type, list_to_filter)

print(filter_list([22, True, 'Hello', 4.4], int))
print(filter_list([22, True, 'Hello', 4.4], str))
print(filter_list([22, True, 'Hello', 4.4], bool))
