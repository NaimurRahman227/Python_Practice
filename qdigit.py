user_input = input('Enter a number :')

separated ='"'.join(user_input[::-1])

print(separated)


t = int(input())

for i in range(t):
    user_input = input('Ekta number handa :')

    modified = int(user_input)
    if modified == 0:
        print(0)
        continue
    while modified > 0 :
        print(modified % 10 , end = ' ')
        modified //= 10
    print()


nunu = [34, 33333333333333, 23, 5,  6, 7, 7, 7]
nunu[1] = 33
print(nunu)

stact = []
stact.append(3)
stact.append(4) 
stact.append(5)
stact.append(6)
stact.append(7)
stact.append(8)

print(stact)

print(stact.pop())
print(stact.pop())
print(stact.pop())
print(stact.pop())
