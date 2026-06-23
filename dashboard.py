import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("NetFlix.csv")


print(df.head())
df.info()

print("\nDuplicate Rows:", df.duplicated().sum())
print("\nMissing Values:")
print(df.isna().sum())


df["director"] = df["director"].fillna("N/A")
df["cast"] = df["cast"].fillna("N/A")
df["country"] = df["country"].fillna("N/A")
df["rating"] = df["rating"].fillna("N/A")

df.dropna(subset=["date_added"], inplace=True)

df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)


df.dropna(subset=["date_added"], inplace=True)

print("\nMissing Values After Cleaning:")
print(df.isna().sum())

content_distribution = df["type"].value_counts(normalize=True) * 100

print("\nContent Distribution:")
print(content_distribution)

plt.figure(figsize=(6, 6))
plt.pie(
    content_distribution,
    labels=content_distribution.index,
    autopct="%1.1f%%"
)
plt.title("Netflix Content Distribution")
plt.show()

plt.figure(figsize=(10, 5))
df["country"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Countries")
plt.ylabel("Count")
plt.show()


if "listed_in" in df.columns:
    plt.figure(figsize=(10, 5))
    df["listed_in"].value_counts().head(10).plot(kind="barh")
    plt.title("Top Genres")
    plt.show()

df["month"] = df["date_added"].dt.to_period("M").dt.to_timestamp()

monthly_content = df.groupby("month")["type"].count()

plt.figure(figsize=(14, 5))
monthly_content.plot(
    kind="line",
    marker="o",
    grid=True
)
plt.title("Content Growth Over Time")
plt.xlabel("Month")
plt.ylabel("Number of Titles Added")
plt.show()