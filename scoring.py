from collections import Counter

GENRE_WEIGHT = 1.0      # generally lowest value
DIRECTOR_WEIGHT = 3.0   # generally highest value
ACTOR_WEIGHT = 1.5      # generally medium value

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

def score(movie, profile):

    genre_part = sum(profile["genres"].get(g, 0) for g in movie["genre_ids"])
    director_part = sum(profile["directors"].get(d, 0) for d in movie["director_ids"])
    actor_part = sum(profile["actors"].get(a, 0) for a in movie["actor_ids"])

    return (genre_part * GENRE_WEIGHT
    + director_part * DIRECTOR_WEIGHT
    + actor_part * ACTOR_WEIGHT)

def select_to_notify(scores, threshold):

    selected = [movie for movie in scores if movie["score"] >= threshold and movie["notified_at"] is None]

    return sorted(selected, key=lambda m: m["score"], reverse=True)


if __name__ == "__main__":

    movies = [
        {"genre_ids": [1, 2], "director_ids": [10], "actor_ids": [100]},
        {"genre_ids": [1],    "director_ids": [11], "actor_ids": [100]},
    ]

    movie_a = {"genre_ids": [878, 35], "director_ids": [525], "actor_ids": [999]}
    movie_b = {"genre_ids": [28, 35], "director_ids": [525], "actor_ids": [6193]}
    profile = {
        "genres":    {878: 0.6, 28: 0.4},
        "directors": {525: 0.1},
        "actors":    {6193: 0.2},
    }
    print(score(movie_a, profile))
    print(score(movie_b, profile))
    #print(build_profile(movies))
