def route_info(route):
    if ('distance' in route) and (isinstance(route['distance'], (int))):
        return f"'Distance to your destination is {route['distance']} Km.'"
    elif ('time' in route) and ('speed' in route):
        return f"'Distance to your destination is {route['time'] * route['speed']} Km.'"
    else:
        return "'No distance info is available'"


print(route_info({"distance": 10}))
print(route_info({"time": 2, "speed": 50}))
print(route_info({"time": 2}))
