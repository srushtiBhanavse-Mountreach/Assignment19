#Q.9

print("Before Encoding")
print(df[["Income_Level"]].head())

encoded = pd.get_dummies(df, columns=["Income_Level"])

print("\nAfter Encoding")
print(encoded.head())