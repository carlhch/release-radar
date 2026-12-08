from collections import Counter

def share_of(liked_movies, key):

    if not liked_movies:
        return {}

    total = len(liked_movies)
    item_counts = Counter()

    for movie in liked_movies:
        item_counts.update(movie[key])

    item_shares = {item_id: count / total for item_id, count in item_counts.items()}

    return item_shares


def build_profile(liked_movies):
    return {
        "genres": share_of(liked_movies, "genre_ids"), 
        "directors": share_of(liked_movies, "director_ids"), 
        "actors": share_of(liked_movies, "actor_ids")
    }


if __name__ == "__main__":

    movies = [
        {"genre_ids": [1, 2], "director_ids": [10], "actor_ids": [100]},
        {"genre_ids": [1],    "director_ids": [11], "actor_ids": [100]},
    ]

    print(build_profile(movies))
