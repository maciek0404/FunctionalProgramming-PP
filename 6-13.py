import matplotlib.pyplot as plt

classification = [
    {"country":"Denmark","gold":2,"silver":4,"bronze":6},
    {"country":"Finland","gold":5,"silver":0,"bronze":4},
    {"country":"USA","gold":12,"silver":5,"bronze":11},
    {"country":"Peru","gold":0,"silver":1,"bronze":7}
]

countries = list(map(lambda x: x["country"], classification))
gold = list(map(lambda x: x["gold"], classification))
silver = list(map(lambda x: x["silver"], classification))
bronze = list(map(lambda x: x["bronze"], classification))

plt.bar(countries, gold, color='#FFD700', label='Gold')
plt.bar(countries, silver, bottom=gold, color='#C0C0C0', label='Silver') 

gold_silver = [g + s for g, s in zip(gold, silver)]
plt.bar(countries, bronze, bottom=gold_silver, color='#CD7F32', label='Bronze') 

plt.title("Medal Classification")
plt.xlabel("Countries")
plt.ylabel("Amount of Medals")
plt.legend()

plt.show()