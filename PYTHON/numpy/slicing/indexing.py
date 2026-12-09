import numpy as np

a = np.arange(1, 11, 2)

b = np.eye(3)

c = np.array([
   [[1, 2, 3], [1, 2, 3]],
   [[1, 2, 3], [1, 2, 3]]
])

print(a)
print()
print(b)
print()
print(c)
print()

print(a[1])
print(b[1][1], b[1, 1]) #
print(c[0][1][2], c[0, 1, 2]) # 