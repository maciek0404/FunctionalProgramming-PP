grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]

result = list(filter(lambda x: x != 2.0, grades))
average = sum(result) / len(result)

print(f"Arithmetic mean for grades <> 2.0 is {average:.2f}")
