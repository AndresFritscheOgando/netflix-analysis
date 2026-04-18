# Pandas Challenges — Netflix Shows Dataset (Kaggle: `netflix_titles.csv`)

You downloaded the dataset from Kaggle (`shivamb/netflix-shows`). These exercises are **easy → medium** and are designed to be solved using **pandas only** (plus standard Python).

## Assumptions / Setup (adjust as needed)
- File name: `netflix_titles.csv`
- Typical columns include: `show_id, type, title, director, cast, country, date_added, release_year, rating, duration, listed_in, description`.
- Create a DataFrame named `df`.
- Challenge yourself to:
  - Prefer vectorized ops over loops.
  - Avoid manual Python parsing when a pandas method exists.
  - Keep results as DataFrames/Series (don’t print-only).

---

## A) Selecting (10 challenges)
1. Load the CSV and return a DataFrame with **only**: `title`, `type`, `release_year`, `rating`.
2. Return the **first 7 rows** and **only** the columns from `director` through `country` (inclusive) using label-based selection.
3. Return the **last 12 rows** but **exclude** the `description` column.
4. Set the index to `show_id` (without losing the column), then select **one specific show** by its `show_id` and return its full row.
5. Select rows **10 through 25** (inclusive) and return only `title` and `listed_in` using position-based selection.
6. Select **all rows** where `type` is not missing, but return **only** the columns whose names contain the substring `date`.
7. Create a new DataFrame containing `title` plus **all columns that are object/string dtype** (don’t hardcode the names).
8. Return a DataFrame of `title` and `duration`, but **rename** them to `name` and `runtime_raw` *in the selection step*.
9. Build a DataFrame containing `title`, `rating`, and `release_year`, then reorder the columns to: `release_year`, `title`, `rating`.
10. Create a DataFrame with a **MultiIndex** on rows using (`type`, `release_year`) and then select all entries for one `type` (e.g., Movies) with a single selection expression.

---

## B) Filtering (10 challenges)
1. Filter to only `type == "Movie"` and return the count of remaining rows.
2. Filter to titles added in **2019** (based on `date_added`) and return `title` + `date_added`.
3. Filter to rows where `director` is missing but `cast` is present.
4. Filter to titles where `country` contains `"United States"` (treat missing safely).
5. Filter to titles where `listed_in` contains either `"Documentaries"` or `"Stand-Up Comedy"`.
6. Filter to titles where `rating` is in a given set (e.g., `{"TV-MA", "R", "PG-13"}`) using membership methods.
7. Filter to rows where `release_year` is between 2010 and 2020 inclusive.
8. Filter to rows where `title` starts with a vowel (A/E/I/O/U), case-insensitive.
9. Filter to rows where `duration` indicates **at least 2 Seasons** (you’ll need to interpret the text in `duration`).
10. Use `DataFrame.query()` to filter for movies released after 2015 with a non-null rating, returning `title`, `release_year`, `rating`.

---

## C) Other pandas challenges (30 challenges)

### Cleaning & types
1. Convert `date_added` to a datetime dtype, coercing invalid values to missing.
2. Create a column `year_added` extracted from `date_added`.
3. Create a column `month_added` as the month name (e.g., January) from `date_added`.
4. Standardize `country` by stripping whitespace around country names (without splitting yet).
5. Replace empty strings in `director`, `cast`, and `country` with missing values.
6. Create `is_director_known` as a boolean indicating whether `director` is present.

### String operations
7. Create `title_len` = number of characters in `title`.
8. Create `title_word_count` = number of words in `title`.
9. Create `has_comma_in_cast` indicating whether `cast` contains a comma.
10. Create a new column `primary_genre` by taking the first genre in `listed_in` (before the first comma).
11. Find the 20 most common words in `description` (case-insensitive, ignore missing) and return as a Series.
12. Create a column `description_has_netflix` indicating whether `description` mentions “netflix” (case-insensitive).

### Duration parsing (easy → medium)
13. Create `duration_num` extracting the leading number from `duration`.
14. Create `duration_unit` extracting whether it’s `"min"` or `"Season(s)"` (or similar) from `duration`.
15. For Movies only, create `movie_minutes` as an integer minutes column (missing for non-movies).
16. For TV Shows only, create `seasons` as an integer seasons column (missing for non-TV shows).

### Sorting & ranking
17. Return the 15 **most recently added** titles (based on `date_added`), showing `title` and `date_added`.
18. For each `type`, return the 10 newest titles by `release_year` (handle ties deterministically).
19. Find the top 10 `directors` by number of titles (excluding missing directors).

### Aggregation & groupby
20. Compute counts of titles by `type`.
21. Compute counts of titles by `rating`, sorted descending.
22. Compute the median `movie_minutes` by `rating` (Movies only).
23. For each `release_year`, compute how many titles were added (based on `date_added`) and return the top 10 years by additions.
24. For each `type`, compute the percentage of rows with missing `director`.
25. For each `month_added`, compute how many Movies vs TV Shows were added.

### Pivoting & reshaping
26. Create a pivot table of counts with `release_year` as rows and `type` as columns.
27. Create a pivot table where rows are `rating`, columns are `type`, values are median movie minutes / median seasons (choose appropriate metric per type).
28. Use `melt()` to turn `director`, `cast`, and `country` into a long format with columns `show_id`, `field`, `value` (keep missing handling sensible).

### Working with lists (split/explode)
29. Split `listed_in` into a list of genres and `explode` it so each row has exactly one genre; compute the top 15 genres.
30. Split `country` into a list and `explode` it so each row has exactly one country; compute the top 15 countries.
31. After exploding countries, compute counts by (`country`, `type`).
32. After exploding genres, compute the earliest and latest `release_year` per genre.

### Duplicates & quality checks
33. Check whether `title` contains duplicates; return the duplicated titles and how many times each occurs.
34. For duplicated titles, compare their `show_id` and `type` to see if duplicates are exact or differ.
35. Identify rows where `rating` is missing but `description` is present; return a small sample.

### Joins / combining (medium)
36. Create a separate DataFrame of unique directors with a computed `title_count` and merge it back onto the original `df`.
37. Create a separate DataFrame of (country → total_titles) from the exploded countries table, then merge it back to the exploded table to compute each country’s share.

### Advanced selection patterns
38. Within each `rating`, select the single title with the longest `description` (break ties deterministically).
39. Within each `release_year`, select the top 3 most common genres (requires exploded genres).
40. Find titles where `title` is an anagram of another title (ignore spaces/punctuation; you decide a normalization), and return the groups.
41. Find directors who have worked in **3+ distinct countries** (requires exploded countries and non-missing directors).

### Time series-ish
42. Create a monthly time series of titles added (count by month from `date_added`) and return it sorted by time.
43. Compute the month-over-month percent change of titles added.
44. Identify the single month with the largest increase in titles added compared to the prior month.

### Export / presentation
45. Create a clean summary table with one row per `type` including: total titles, earliest release year, latest release year, most common rating.
46. Create a table of the top 20 directors with columns: `director`, `movie_count`, `tv_count`, `total_count`.
47. Create a “data dictionary” DataFrame listing each column, dtype, non-null count, null count, and number of unique values.
48. Save a filtered DataFrame (you choose a meaningful filter) to a new CSV with no index.
49. Save a pivot table from one of the challenges to an Excel file with a descriptive sheet name.
50. Create a function `make_genre_report(df)` that returns a DataFrame of genre stats (count, earliest year, latest year) using the exploded genres approach.

---

## Optional constraints (use for extra difficulty)
- Do challenges 20–30 without using `value_counts()`.
- Do challenges 13–16 without using regex.
- Do challenges 29–32 without creating intermediate variables (single chained expression).

