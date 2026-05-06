import numpy as np

ar1 = np.array([1,2,3,4])
ar2 = np.random.randint(1 ,10 , (2 ,4))
newqr = ar1 + ar2

print(newqr)

# comparison operator  

print(ar1 > ar2)
print(ar2)
hort_sort = np.sort(ar2 , axis = 1)
print(hort_sort)

print(ar2)

vert_sort = np.sort(ar2 , axis =0)

print(vert_sort)

study_hours = np.array([2,3,5,6,7,8,9])
scores = np.array([66,77,88,99,111,112,114])

data = np.array([study_hours , scores])

cortelation = np.corrcoef(data)

print('Corelation Matrix :' , cortelation)

#linear Algebra 

a= np.random.randint(1,50 , (2,3))
b= np.random.randint(51 , 100 , (3,3))

print(a)
print(b)

dot_product = np.dot(a , b)

print(dot_product)

det_of_b = np.linalg.det(b)

print(det_of_b)
