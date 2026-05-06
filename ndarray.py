import numpy as np
arrar2 = np.array([
    # [1,2,3]
    # [1,2,3],

    [[1,2,3],
    [1,2,3]],

    [[1,2,3],
    [1,2,3]]
])
ndarray = np.zeros((1 , 3))

print(ndarray)
print(ndarray.shape)
print(ndarray.size)
print(ndarray.dtype)
print(ndarray.ndim)

newndarray = np.zeros_like(arrar2)

print(newndarray)

ndarr = np.ones((3,4))

print(ndarr)

nd = np.full((4,3) , 2)
print(nd)

#array creation with random values

newrund = np.random.randint(1 , 100 ,(2,3))

print(newrund)

arragnge = np.arange(0 , 100 ,5).reshape(4,5)

print(arragnge.ndim)


linear = np.linspace(1 , 10 , 114)

print(linear)

#now log space


newlog = np.logspace(1 ,10 , 10 , base = 2)

print(newlog)

#diagoanal matrix creation

newdiag = np.diag([1,2,3,4])
print(newdiag)

identity = np.eye(4 , 5 , 1)
print(identity)
print(identity.shape)
print(identity.size)
print(identity.ndim)