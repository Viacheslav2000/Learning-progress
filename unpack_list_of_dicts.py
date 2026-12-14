dictionary_list = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35}
]

person_1, person_2, person_3 = dictionary_list


def person_info(name, age):
    return f"{name} is {age} years old."


print(person_info(**person_1))
print(person_info(**person_2))
print(person_info(**person_3))
