import numpy as np

a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

print(np.concatenate((a, b))) # existing axis


p = np.array([
   [1, 2, 3 ],
   [4, 5, 6]
])

q = np.array([
   [1, 1, 1],
   [2, 2, 2]
])

print(np.concatenate((p, q), axis=0))
print(np.concatenate((p, q), axis=1))

print()

print(np.vstack((a, b)))
print(np.hstack((a, b)))

print()

print(np.stack((a, b))) # new axis
print(np.stack((a, b), axis=1))
