import numpy as np
ndarray1 = np.array([1,2,3,4,5,6])
ndarray = np.random.randint(1, 20 ,(4,3))

print(ndarray)
print(ndarray1[3])

#indexing for 2d array

print(ndarray[1][2])

new_nd1 = ndarray1[1:4].copy()

print(new_nd1)

new_row = ndarray[0:1 ,]
print(new_row)
new_col = ndarray[ 2: , 1:3]

print(new_col)


new_nd1 [1] = 00000

print(new_nd1)
print(ndarray1)

for i in np.nditer(ndarray):
    print(i)


nda = ndarray.flatten()

print(nda)

ndaa = np.ravel(ndarray , order = 'F' )
print(ndaa)

