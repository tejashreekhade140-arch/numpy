import numpy as np

A=np.array([
    [1,2],
    [3,4]
])

B=np.array([
    [2,3],
    [4,5]
])
print(A*B) #Element wise Multiplication
print(A@B) # MAtrix Multiplication

#transpose
print(A.T)

#vecctor length
v=np.array([3,4])
print(np.linalg.norm(v))