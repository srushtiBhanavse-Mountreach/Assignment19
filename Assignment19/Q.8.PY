#Q.8

X = df.drop("MedHouseVal", axis=1)

# Remove the categorical column before scaling
X = X.drop("Income_Level", axis=1)

y = df["MedHouseVal"]

print("Independent Features:")
print(X.columns)

print("\nDependent Feature:")
print(y.name)