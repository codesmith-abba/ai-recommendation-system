import pandas as pd
from recommender.engine import *

data = {
    "user": ["A", "A", "A", "B", "B", "C", "C", "C"],
    "item": ["Movie1", "Movie2", "Movie3", "Movie1", "Movie4", "Movie2", "Movie3", "Movie4"],
    "rating": [5, 3, 4, 4, 5, 2, 5, 4]
}

df = pd.DataFrame(data)

# Create user-item matrix
matrix = df.pivot_table(index="user", columns="item", values="rating")

matrix_filled = matrix.fillna(0)

similarity_df = build_similarity(matrix_filled)

# item_matrix = matrix_filled.T

# item_similarity = cosine_similarity(item_matrix)

# item_similarity_df = pd.DataFrame(
#     item_similarity,
#     index=item_matrix.index,
#     columns=item_matrix.index
# )

# similar_movies = item_similarity_df["Movie1"].sort_values(ascending=False)


# result = recommend_movies("A", matrix, similarity_df, top_n=3)

# print("Recommendations for User A:")
# print(result)


