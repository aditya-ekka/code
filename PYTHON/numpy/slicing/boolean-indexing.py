import numpy as np

a = np.array([10, 25, 30, 45, 50])

b = np.array([
   [1, 2, 3],
   [4, 5, 6], 
   [7, 8, 9]
])

print(a[a >= 30])
print()

print(a[a % 2 == 0])
print()

print(b[b % 2 == 0])