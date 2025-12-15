arr = [("Smith","Lucy"),("Jones","Janet"),("Lee","Jerry"),
   ("Jackson","Peter"),("Johnson","Rick"),
   ("Lewis","Terry"),("Clarke","Robin")]

result = map(lambda x: f'{x[0].upper()},{x[1]}',arr)
for line in result:
    print(line)