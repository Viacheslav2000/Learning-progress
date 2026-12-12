cars = ['mercedes', 'bmw', 'audi', 'porsche', 'ferrari']

prices = [100000, 80000, 90000, 120000, 150000]


def merge_lists_to_dict(cars, prices):
    dikt1 = dict(zip(cars, prices))
    return dikt1


result = merge_lists_to_dict(cars, prices)
print(result)
