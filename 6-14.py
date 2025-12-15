bev = [508,500,512,499,492,511,503,476,501,509]

b = list(filter(lambda x:abs(x-500)>0.02*500,bev))
def perc(part,whole):
    return (len(part)/len(whole))*100
print(bev)
print(b)
print(perc(b,bev))