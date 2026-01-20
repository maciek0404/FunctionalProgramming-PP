initials = lambda name, surname: name[0] + surname[0]

name = str(input("Enter your name: "))
surname = str(input("Enter your surname: "))

result = initials(name, surname)

print(result)