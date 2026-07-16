
# Q1 to Q4


# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import fetch_california_housing

# -------------------------------
# Q1 & Q2
# Load Dataset
# -------------------------------

housing = fetch_california_housing(as_frame=True)

df = housing.frame

print("First 10 Rows:\n")
print(df.head(10))

print("\nShape of Dataset:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)