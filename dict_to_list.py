
def dict_to_list(Dikt_1):
    result = []
    for k, v in Dikt_1.items():
        if isinstance(v, int):
            result.append((k, v*2))
    return (result)


print(dict_to_list({'apple': 10, 'banana': 15, 'kiwi': 20}))
