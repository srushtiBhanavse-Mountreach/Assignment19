#Q.5

numeric_cols = df.select_dtypes(include=np.number).columns

df[numeric_cols].hist(figsize=(15,12), bins=20)

plt.suptitle("Histogram of Numeric Features", fontsize=16)
plt.show()