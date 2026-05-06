f= 898
print(type(f))


for i in range(10):
    print('i love yor naimur')

k = 1

while k <= 10 :
    print('i love my wife')
    k = k+1

print(k)

#break and continue statement

sum = 0

for i in range(10):
    sum = sum + i
    print( i , 'i is added to the sum')

print(sum)

for i in range(15):
    if i % 2 == 0:
        continue
    sum = sum + i
print(sum)

accuracy = 94 
for i in range(10):
    accuracy = accuracy + 1
    print(accuracy)
    if accuracy == 100:
        break


inputt = input('enter the numbers :').split()
inputt = [int(num) for num in inputt]

# maxnum = 0
# for i in inputt:
#     if i > maxnum:
#         maxnum = i

# print(f'max num is {maxnum}')
evennum = []
oddnum = []
for i in inputt:
    if i % 2 == 0:
        evennum.append(i)
    else :
        oddnum.append(i)

print(evennum)
print(oddnum)

