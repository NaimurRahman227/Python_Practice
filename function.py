def greeting(names):
    print(f'hello {names}')

greeting('naimur')

def square(a,b):
    a = a**2
    b = b**2
    return a+b
added = square(12, 23)
print(added)

def variable_args(*args):
    summation = 0
    for i in args:
        i = i**2
        summation += i
    return summation

result = variable_args(23,24, 56, 78,34)
print(result)

#keyword arguments
def employee(**kwargs):
    for i ,j in kwargs.items():
        print(f'{i} : {j}')
now = employee(name = 'naimur' , goal = 'techie' , salary = 200000)

def give_possibility():
    return 10 , 34

print(type(give_possibility()))


#iterator and generator
sett = {23 ,33 ,4 ,55, 67,88}
s_iter = iter(sett)

print(type(s_iter))

print(next(s_iter))
print(next(s_iter))
print(next(s_iter))
print(next(s_iter))

#generator
dset =[x for x in range(500)]
print(dset)

def data_loader(a , dset):
    for i in range(0 , len(dset) , a):
        yield dset[i : i+a]

x = data_loader(5 , dset)

print(next(x))
print(next(x))

#lambda function
sqr_add = (lambda x , y : x**2 + y**2)
print(sqr_add(2 , 4))

##map function
senrt= 'heloo guys are you ready for the blast'

string = list(map(str.upper , senrt))

print(string)

string1 = ' '.join(string)
print(string1)

arr = [34,45,66,77,88,99]
lius = list(map(lambda x:x**2 if x%2==0 else x , arr))
print(lius)

##filter function

numbers = [x for x in range(100)]

odd = list(filter(lambda x:x % 2 !=0 , numbers))

print(odd)

vowel = list(filter(lambda x:x in 'AEIOU', string))

print(vowel)

from functools import reduce
