arr = [x for x in range(1,21)]
new = list(filter(lambda x:x%2==0 and x%3==0, arr))
print(new)