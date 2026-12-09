import numpy as np

a = np.array([
   [[1, 2, 3], [1, 2, 3]],
   [[1, 2, 3], [1, 2, 3]]
], dtype=np.int16)

print(a)
print(a.dtype) 
print(a.itemsize) # memory per element

"""
int64, int32, float32, float64, bool, complex128
"""