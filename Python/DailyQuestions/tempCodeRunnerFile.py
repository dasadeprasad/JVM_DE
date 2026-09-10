import numpy as np
import pandas as pd

# 1. Create a flat array of 12 elements
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

# 2. Reshape to a 4x3 matrix and convert to DataFrame
df = pd.DataFrame(arr.reshape(4, 3), columns=['A', 'B', 'C'])