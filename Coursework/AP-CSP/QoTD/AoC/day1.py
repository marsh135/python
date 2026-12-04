import numpy as np
import pandas as pd
data= pd.read_csv("aoc.csv")

dl = data["DATA"].value_counts().tail(3)
print(dl)


