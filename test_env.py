import sys
import numpy
print("Running with:", sys.executable)
print("NumPy version:", numpy.__version__)

import pandas as pd

df = pd.DataFrame({
    'A': [1,2,3],
    'B': [4,5,6]
})
print(df.describe())

