
def merge_lists_to_dict(cars, prices):
    return dict(zip(cars, prices))


result = merge_lists_to_dict(cars=['mercedes', 'bmw', 'audi', 'porsche', 'ferrari'], prices=[
                             100000, 80000, 90000, 120000, 150000])
cars = ['mercedes', 'bmw', 'audi', 'porsche', 'ferrari']
result_2 = merge_lists_to_dict(
    cars, prices=[30000, 25000, 40000, 35000, 50000])
print(result)
print(result_2)
