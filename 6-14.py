bottles = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]
capacity = 500
tolerance_percent = 2

def check_incorrect(base_capacity, tolerance):
    limit = base_capacity * (tolerance / 100)
    return lambda amount: amount < (base_capacity - limit) or amount > (base_capacity + limit)

is_incorrect = check_incorrect(capacity, tolerance_percent)

incorrect_bottles = list(filter(is_incorrect, bottles))

percentage = (len(incorrect_bottles) / len(bottles)) * 100


print(f"Bottle capacity:    {capacity}ml")
print(f"Filling tolerance:  {tolerance_percent}%")
print(f"Filled bottles:     {','.join(map(str, bottles))}")
print(f"Incorrectly filled: {int(percentage)}%")