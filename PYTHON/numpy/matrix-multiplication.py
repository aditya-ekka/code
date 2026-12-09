import numpy as np

# element wise multiplication

a = np.array([
   [1, 2],
   [3, 4]
])

b = np.array([
   [5, 6],
   [7, 8]
])

print (a * b)

# matrix multiplication

print (a @ b)
print(np.matmul(a, b))
print(np.dot(a, b))