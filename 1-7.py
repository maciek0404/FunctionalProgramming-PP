is_even = lambda number: number % 2 == 0

test_numbers = [2, 5, 10, 13, 0, -4]

for n in test_numbers:
    print(f"Liczba {n} jest parzysta: {is_even(n)}")