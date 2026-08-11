print("=" * 50)
print("CODEALPHA DATA ANALYTICS INTERNSHIP")
print("TASK 3 - DATA VISUALIZATION")
print("Netflix Titles Dataset")
print("=" * 50)
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("dataset/netflix_titles.csv")

# Display basic information
print("Dataset loaded successfully!")
print("Shape:", df.shape)
print(df.head())
print(df.head())

# Visualization style
sns.set_theme(style="whitegrid")

# ---------------------------------------
# Visualization 1: Movies vs TV Shows
# ---------------------------------------

sns.set_theme(style="whitegrid")

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="type")

plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")


plt.tight_layout()
plt.savefig("Task_3_Data_Visualization/charts/movies_vs_tv.png")
plt.show()

print("\nInsight:")
print("Netflix has significantly more Movies than TV Shows in the dataset.")
print("This indicates that movies make up the larger share of Netflix's content library.")
# ---------------------------------------
# Visualization 2: Content Added by Year
# ---------------------------------------

df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

df["year_added"] = df["date_added"].dt.year

year_counts = df["year_added"].value_counts().sort_index()

plt.figure(figsize=(12, 6))

plt.plot(
    year_counts.index,
    year_counts.values,
    marker="o"
)

plt.title("Netflix Content Added by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("Task_3_Data_Visualization/charts/content_by_year.png")
plt.show()

print("\nInsight:")
print("The number of Netflix titles added increased significantly over the years.")
print("This shows the rapid expansion of Netflix's content library over time.")

# ---------------------------------------
# Visualization 3: Top 10 Countries
# ---------------------------------------

country_counts = df["country"].dropna().str.split(", ").explode().value_counts().head(10)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=country_counts.values,
    y=country_counts.index
)

plt.title("Top 10 Countries by Number of Netflix Titles")
plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.tight_layout()
plt.savefig("Task_3_Data_Visualization/charts/top_countries.png")
plt.show()
# Insight
print("\nInsight:")
print("Netflix content releases increased significantly over the years.")
print("This indicates that Netflix has expanded its content library rapidly, especially in recent years.")

# ---------------------------------------
# Visualization 4: Top 10 Genres
# ---------------------------------------

genre_data = df["listed_in"].dropna().str.split(", ").explode()

top_genres = genre_data.value_counts().head(10)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=top_genres.values,
    y=top_genres.index
)

plt.title("Top 10 Genres on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

plt.tight_layout()
plt.savefig("Task_3_Data_Visualization/charts/top_genres.png")
plt.show()
print("\nInsight:")
print("The most common genres on Netflix are concentrated in a few major categories.")
print("This shows that Netflix has a strong focus on popular entertainment genres, especially those with broad audience appeal.")

# ---------------------------------------
# Visualization 5: Netflix Content Ratings
# ---------------------------------------

rating_counts = df["rating"].value_counts().head(10)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=rating_counts.values,
    y=rating_counts.index
)

plt.title("Top Netflix Content Ratings")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")

plt.tight_layout()
plt.savefig("Task_3_Data_Visualization/charts/ratings.png")
plt.show()
print("\nInsight:")
print(f"The most common Netflix content rating is '{rating_counts.index[0]}', with {rating_counts.iloc[0]} titles.")
print("The ratings distribution shows that Netflix offers content targeted at a wide range of audience age groups.")
# ---------------------------------------
# Visualization 6: Content by Release Year
# ---------------------------------------

release_year_counts = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(12, 6))

plt.plot(
    release_year_counts.index,
    release_year_counts.values
)

plt.title("Netflix Content by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.tight_layout()
plt.savefig("Task_3_Data_Visualization/charts/release_year.png")
plt.show()
print("\nInsight:")
print("The distribution of Netflix content varies across different release years.")
print("The dataset shows a strong concentration of titles released in more recent years, reflecting the growth of Netflix's content library.")
# ---------------------------------------
# Visualization 7: Movie Duration
# ---------------------------------------

movies = df[df["type"] == "Movie"].copy()

movies["duration_minutes"] = (
    movies["duration"]
    .str.extract(r"(\d+)")
    .astype(float)
)

plt.figure(figsize=(10, 6))

sns.histplot(
    movies["duration_minutes"].dropna(),
    bins=30,
    kde=True
)

plt.title("Distribution of Movie Durations")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Movies")

plt.tight_layout()
plt.savefig("Task_3_Data_Visualization/charts/movie_duration.png")
plt.show()
print("\nInsight:")
print("Most movies in the Netflix dataset have durations concentrated around the typical feature-film length.")
print("The distribution shows that extremely short and extremely long movies are less common.")

