import numpy as np

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

b = a.flatten() # returns a copy, doesnot modify a
c = a.ravel() ###

print(b)
print(c)