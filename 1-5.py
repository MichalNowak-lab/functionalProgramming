def avg_speed(distance,hours,minutes):
    time=hours+minutes/60
    avg = distance/time
    return round(avg,1)
distance = int(input('dist: '))
hours = int(input('hours: '))
min = int(input('min: '))
print(avg_speed(distance,hours,min))