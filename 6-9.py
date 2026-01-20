temperatures = {"Krakow":7,"Warszawa":-2,"Sopot":4,"Koszalin":-1,"Opole":3}

tempplus = filter(lambda x: x[1] > 0, temperatures.items())

cities = map(lambda x: x[0], tempplus)

print("Cities with positive temperatures:", " ".join(cities))