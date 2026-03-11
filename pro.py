# Step 1: Import libraries
try:
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    import os
except ImportError as e:
    print(f"Error importing required libraries: {e}")
    print("Please install required packages using: pip install pandas matplotlib seaborn")
    exit()

# Step 2: Load Dataset
if not os.path.exists(r"C:\Users\jyot9\OneDrive\Desktop"):
    print("path does not exist. Please check the file path and try again.")
    exit()

df = pd.read_csv(r"C:\Users\jyot9\OneDrive\Desktop\netflix_titles.csv")

# Step 3: See first five rows of data set
print(df.head())

# Step 4: See information of dataset
print(df.info())

# Step 5: count Movies vs TV Shows
type_count = df['type'].value_counts()
print(type_count)

# Step 6: Make chart Movies vs TV Shows 
type_count.plot(kind='bar')
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.show()

# Step 7: Find Top 10 release years 
year_count = df['release_year'].value_counts().head(10)
print(year_count)

# Step 8: Make graph of Release year 
year_count.plot(kind='bar')
plt.title("Top 10 Years with Most Content")
plt.xlabel("Year")
plt.ylabel("Number of Shows")
plt.show()

# Step 9: Top 10 countries
country_count = df['country'].value_counts().head(10)
print(country_count)

# Step 10: make graph of Countries
country_count.plot(kind='bar')
plt.title("Top Countries Producing Netflix Content")
plt.xlabel("Country")
plt.ylabel("Count")
plt.show()

# Step 11: Find Top genres 
genre_count = df['listed_in'].value_counts().head(10)
print(genre_count)

# Step 12: Make graph of Genres
genre_count.plot(kind='bar')
plt.title("Top Genres on Netflix")
plt.xlabel("Genre")
plt.ylabel("Count")
plt.show()

# Graph 1: Movies vs TV Shows
sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows on Netflix")
plt.show()

# Graph 2: Top 10 Countries with Most Content
top_countries = df['country'].value_counts().head(10)
top_countries.plot(kind='bar')
plt.title("Top 10 Countries with Most Netflix Content")
plt.xlabel("Country")
plt.ylabel("Number of Shows")
plt.show()

# Graph 3: Content Added Over the Years
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year

sns.countplot(x='year_added', data=df)
plt.xticks(rotation=90)
plt.title("Content Added Over the Years")
plt.show()