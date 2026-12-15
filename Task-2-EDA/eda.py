import pandas as pd

data = pd.read_csv("titanic.csv")

print(data.head())
print("\nDataset Information:")
print(data.info())

print("\nDataset Shape:")
print(data.shape)
print("\nMissing Values:")
print(data.isnull().sum())
print("\nDuplicate Rows:")
print(data.duplicated().sum())
print("\nStatistical Summary:")
print(data.describe())
print("\nSurvival Count:")
print(data["Survived"].value_counts())
print("\nSurvival Rate by Gender:")
print(data.groupby("Sex")["Survived"].mean())
print("\nSurvival Rate by Passenger Class:")
print(data.groupby("Pclass")["Survived"].mean())
import matplotlib.pyplot as plt
import seaborn as sns

sns.countplot(x="Survived", data=data)
plt.title("Titanic Survival Count")
plt.xlabel("Survived (0 = No, 1 = Yes)")
plt.ylabel("Number of Passengers")
plt.show()
sns.barplot(x="Sex", y="Survived", data=data)
plt.title("Survival Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("Survival Rate")
plt.show()
sns.barplot(x="Pclass", y="Survived", data=data)
plt.title("Survival Rate by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")
plt.show()
sns.histplot(data["Age"].dropna(), bins=20, kde=True)
plt.title("Age Distribution of Passengers")
plt.xlabel("Age")
plt.ylabel("Number of Passengers")
plt.show()
cleaned_data = data.copy()

cleaned_data["Age"] = cleaned_data["Age"].fillna(cleaned_data["Age"].median())

cleaned_data["Embarked"] = cleaned_data["Embarked"].fillna(cleaned_data["Embarked"].mode()[0])

cleaned_data = cleaned_data.drop(columns=["Cabin"])

print("\nMissing Values After Cleaning:")
print(cleaned_data.isnull().sum())
cleaned_data.to_csv("cleaned_titanic.csv", index=False)

print("\nCleaned dataset saved successfully!")