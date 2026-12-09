import numpy as np

a = np.array([
    [[[[[1, 2]]]]]
])

b = np.squeeze(a)

print(b)
print(a.shape, b.shape)

# REMOVES DIMENSION OF SIZE 1
