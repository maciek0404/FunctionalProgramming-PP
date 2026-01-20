import matplotlib.pyplot as plt

data = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

cities = list(map(lambda x: x[0], data.items()))
temperatures = list(map(lambda x: x[1], data.items()))

plt.bar(cities, temperatures, color='skyblue')

plt.title("Temperatury w miastach")
plt.xlabel("Miejscowości")
plt.ylabel("Temperatura [°C]")

plt.show()