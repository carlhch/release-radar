from scoring import build_profile

def test_build_profile_counts_shares():

    movies = [
        {"genre_ids": [1, 2], "director_ids": [10], "actor_ids": [100]},
        {"genre_ids": [1],    "director_ids": [11], "actor_ids": [100]},
    ]
    profile = build_profile(movies)

    assert profile["genres"]    == {1: 1.0, 2: 0.5}
    assert profile["directors"] == {10: 0.5, 11: 0.5}
    assert profile["actors"]    == {100: 1.0}

def test_build_profile_empty():

    movies = []

    profile = build_profile(movies)

    assert profile["genres"]    == { }
    assert profile["directors"] == { }
    assert profile["actors"]    == { }
    