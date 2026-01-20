employees = [
    ("Smith","Lucy"), ("Jones","Janet"), ("Lee","Jerry"),
    ("Jackson","Peter"), ("Johnson","Rick"),
    ("Lewis","Terry"), ("Clarke","Robin")
]

result = map(lambda x: f"{x[0].upper()}, {x[1]}", employees)

for x in result:
    print(x)
