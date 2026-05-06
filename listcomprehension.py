even = []
odd = []
for i in range(100):
    if i % 2 == 0:
        even.append(i)

    else:
        odd.append(i)

print(even)
print(odd)

evencomp = [x for x in range(100) if x % 2 == 0]

print(evencomp)

fruits = ['hawas', 'apple' , 'versace' , 'ck one' , 'clud de nuit']

capitalized = [fruit.capitalize() for fruit in fruits]

print(capitalized)