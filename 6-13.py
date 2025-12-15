import matplotlib.pyplot as plt
participants=[{"country":"Denmark","gold":2,"silver":4,"bronze":6},
{"country":"Finland","gold":5,"silver":0,"bronze":4},
{"country":"USA","gold":12,"silver":5,"bronze":11},
{"country":"Peru","gold":0,"silver":1,"bronze":7}]

countries = list(map(lambda c:c['country'],participants))
medals = list(map(lambda c:c['gold']+c['silver']+c['bronze'],participants))
print(countries)
print(medals)
plt.bar(countries,medals)
plt.title('Olympics')
plt.xlabel('country')
plt.ylabel('medals')
plt.show()