import numpy as np

a = np.array([
   [[1, 2, 3], [1, 2, 3]],
   [[1, 2, 3], [1, 2, 3]]
], dtype=np.int16)

print(a)
print(a.dtype) 
print(a.itemsize)
print(a.size)
print(a.nbytes) # total memory

"""
int64, int32, float32, float64, bool, complex128
"""