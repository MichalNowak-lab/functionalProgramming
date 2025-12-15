import matplotlib.pyplot as plt
arra = {"Krakow":7,"Warszawa":-2,"Sopot":4,"Koszalin":-1,"Opole":3}
cities = list(map(lambda x:x,arra.keys()))
val = list(map(lambda x:x,arra.values()))
print(val)
plt.bar(cities,val)
plt.title("temp in cities")
plt.xlabel('city')
plt.ylabel('temp')
plt.show()