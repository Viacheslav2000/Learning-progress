def update_car_info(**car):
    car['is_available'] = True
    return car


dict_cars = update_car_info(brand='mercedes', price=100000)
print(dict_cars)
