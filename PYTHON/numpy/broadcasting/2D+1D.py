import numpy as np

a = np.array([0, 1, 0])
b = np.array([
   [1, 2, 3],
   [4, 5, 6],
   [7, 8, 9]
])

print( a + b )

"""
broadcasting rule

dimension from right to left :- compatibility
1. if same -> good
2. one of em is 1 -> good
3. one Dimension is missing -> effectively treated as 1

"""

