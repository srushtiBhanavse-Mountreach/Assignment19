#Q.9

print("Before Encoding")
print(df[["Income_Level"]].head())

encoded = pd.get_dummies(df, columns=["Income_Level"])

print("\nAfter Encoding")
print(encoded.head())

#Q.10

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

scaled_df = pd.DataFrame(X_scaled, columns=X.columns)

print(scaled_df.head())