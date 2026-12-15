import pandas as pd

data = pd.read_csv("netflix_titles.csv")

print(data.head())
print("\nDataset Information:")
print(data.info())

print("\nDataset Shape:")
print(data.shape)

print("\nMissing Values:")
print(data.isnull().sum())
import matplotlib.pyplot as plt
import seaborn as sns

sns.countplot(x="type", data=data)

plt.title("Netflix Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")

plt.show()
data["year_added"] = pd.to_datetime(data["date_added"].str.strip(), errors="coerce").dt.year

sns.countplot(x="year_added", data=data)
plt.title("Netflix Content Added by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)

plt.show()
top_countries = data["country"].dropna().str.split(", ").explode().value_counts().head(10)

sns.barplot(x=top_countries.values, y=top_countries.index)

plt.title("Top 10 Countries on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.show()
sns.histplot(data=data, x="release_year", hue="type",
             bins=30, multiple="stack")

plt.title("Netflix Content by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.show()
top_genres = data["listed_in"].str.split(", ").explode().value_counts().head(10)

sns.barplot(x=top_genres.values, y=top_genres.index)

plt.title("Top 10 Genres on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

plt.show()
type_counts = data["type"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(type_counts, labels=type_counts.index,
        autopct="%1.1f%%", startangle=90)

plt.title("Netflix Movies vs TV Shows Percentage")
plt.show()
