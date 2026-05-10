import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


def build_similarity(matrix):
    similarity = cosine_similarity(matrix)

    return pd.DataFrame(
        similarity,
        index=matrix.index,
        columns=matrix.index
    )


def recommend_movies(user, matrix, similarity_df, top_n=3):
    similar_users = similarity_df[user].sort_values(ascending=False)

    user_ratings = matrix.loc[user]
    unseen_movies = user_ratings[user_ratings.isna()].index

    recommendations = {}

    for movie in unseen_movies:
        score = 0

        for other_user in similar_users.index[1:]:

            if similar_users[other_user] < 0.3:
                continue

            if not pd.isna(matrix.loc[other_user, movie]):
                score += (
                    similar_users[other_user]
                    * matrix.loc[other_user, movie]
                )

        recommendations[movie] = score

    sorted_recommendations = sorted(
        recommendations.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return sorted_recommendations[:top_n]