import numpy as np

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(np.resize(a, (3, 2)))
print()
print(np.resize(a, (4, 2)))

# there is also ndarray.resize which modifies original array