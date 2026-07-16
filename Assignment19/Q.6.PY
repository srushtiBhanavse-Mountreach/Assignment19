#Q.6

df["Income_Level"] = pd.cut(
    df["MedInc"],
    bins=[0,2,4,6,20],
    labels=["Low","Medium","High","Very High"]
)

plt.figure(figsize=(8,5))
sns.countplot(x="Income_Level", data=df)

plt.title("Income Level Distribution")
plt.show()