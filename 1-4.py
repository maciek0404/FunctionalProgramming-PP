ms_to_kmh = lambda ms: ms * 3.6

prędkości = [10, 35]

for ms in prędkości:
    kmh = ms_to_kmh(ms)
    print(f"{ms} m/s = {kmh} km/h")
