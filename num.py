#Neumerical Python

import numpy as np

array1 = np.array([1,2,3])

print(array1 * 2)


arrar2 = np.array([
    [1,2,3],
     [1,2,3]

    # [[1,2,3],
    #  [1,2,3]],

    # [[1,2,3],
    #  [1,2,3]]
])

print(arrar2.shape)
print(arrar2.ndim)
print(arrar2.size)
print(arrar2.dtype)

liu = ['baby' , 34 , True]

hue = np.array(liu)
print(hue)
print(hue.dtype)

dicto = {'a' : 10 , 'b' : 90 , 'c' : True }
values = dicto.values()
keys = dicto.keys()
items  = dicto.items()
new_dict = np.array(list(items))

print(new_dict)
print(type(new_dict))
print(new_dict.shape)
print(new_dict.ndim)
print(new_dict.dtype)