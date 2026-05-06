import numpy as np

ndarr1 = np.random.randint(1 , 12 ,(3,3))
ndarr2 = np.random.randint(13 , 25 , (3,3))

print(ndarr1)
print(ndarr2)

con_col = np.concatenate((ndarr1 , ndarr2) , axis = 1)

print(con_col)

con_row = np.concatenate((ndarr1 , ndarr2) , axis = 0)

print(con_row)

trans = np.array([[1,3,4,5] , [6,7,8,9]])
print(trans)

tranposed = trans.T

print(tranposed)

tr = np.random.randint(1,10 , 6)
print(tr)

splittr = np.array_split(tr , 4)
print(splittr)

