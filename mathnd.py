import numpy as np

arr1 = np.array([1,2,3,4,6])
arr2 = np.array([7,8,9,10,11])

n1 = arr1 + arr2
print(n1)

n2 = arr1 - arr2
print(n2)

n3 = arr1 * arr2 
print(n3)

n4 =  arr2 / arr1 
print(n4)

n5 =  arr2 % arr1 
print(n5)

sqrt = np.sqrt(arr1)
print(sqrt)

log_2 = np.log2(arr1)
print(log_2)

summm = np.sum(arr1)
print(summm)

sam = np.cumulative_sum(arr1)
print(sam)