dict_1 = {"name": "John", "age": 30, "city": "New York"}
dict_2 = {'state': 'NY', 'country': 'USA'}
dict_3 = {'age': 25, 'city': 'Los Angeles'}

# result_dict = {
#     **dict_1,
#     **dict_2,
#     **dict_3
# }

# result_dict = {**dict_3, **dict_2, **dict_1}

result_dict = dict_1 | dict_2 | dict_3
print(result_dict)
