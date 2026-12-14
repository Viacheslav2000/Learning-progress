
def dict_to_list(Dikt_1):
    result = []
    for k, v in Dikt_1.items():
        if isinstance(v, int):
            v *= 2
        result.append((k, v))
    return (result)


print(dict_to_list({'apple': 10, 'banana': [], 'kiwi': 20}))
