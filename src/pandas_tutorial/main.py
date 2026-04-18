import pandas as pd


df = pd.read_csv("src/data/netflix_titles.csv")


### 1. How many movies and TV shows are in the dataset?

# movies_count = len(df[df['type'] == 'Movie'])
# tv_shows_count = len(df[df['type'] == 'TV Show'])

## More idiomatic equivalent: 
# df["type"].value_counts() 
# df["type"].eq("Movie").sum()
# df["type"].eq("TV Show").sum())


# print(f"there are: {movies_count} movies in this dataset")
# print(f"there are: {tv_shows_count} tv shows in this dataset")

################################################################################

###Load the CSV and return a DataFrame with **only**: `title`, `type`, `release_year`, `rating`.