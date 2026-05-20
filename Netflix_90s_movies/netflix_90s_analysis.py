import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs/graphs", exist_ok=True)

netflix_df = pd.read_csv("netflix_data.csv", index_col=0)


print(netflix_df.head())

movies_90s = netflix_df[
    (netflix_df["release_year"] >= 1990) &
    (netflix_df["release_year"] < 2000) &
    (netflix_df["type"] == "Movie")
]

movies_00s = netflix_df[
    (netflix_df["release_year"] >= 2000) &
    (netflix_df["type"] == "Movie")
]

duration = int(movies_90s["duration"].mode()[0])
duration_00s = int(movies_00s["duration"].mode()[0])

print("Most common 90s movie duration is " + str(duration) + " minutes")
print("Most common 2000s+ movie duration is " + str(duration_00s) + " minutes")


short_movie_count = int(sum(
    (movies_90s["duration"] < 90) &
    (movies_90s["genre"] == "Action")
))

short_movie_count_00s = int(sum(
    (movies_00s["duration"] < 90) &
    (movies_00s["genre"] == "Action")
))

print("Short 90s Action movies = " + str(short_movie_count))
print("Short 2000s+ Action movies = " + str(short_movie_count_00s))


eras = ["1990s", "2000s+"]
durations = [duration, duration_00s]

plt.figure(figsize=(8, 5))
plt.bar(eras, durations)
plt.xlabel("Era")
plt.ylabel("Most Common Duration in Minutes")
plt.title("Most Common Movie Duration: 1990s vs 2000s+")
plt.savefig("outputs/graphs/movie_duration_comparison.png", bbox_inches="tight")
plt.show()


short_action_counts = [short_movie_count, short_movie_count_00s]

plt.figure(figsize=(8, 5))
plt.bar(eras, short_action_counts)
plt.xlabel("Era")
plt.ylabel("Number of Short Action Movies")
plt.title("Short Action Movies Under 90 Minutes: 1990s vs 2000s+")
plt.savefig("outputs/graphs/short_action_movies_comparison.png", bbox_inches="tight")
plt.show()