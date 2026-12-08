import pytest
from scoring import build_profile, score, GENRE_WEIGHT, DIRECTOR_WEIGHT, ACTOR_WEIGHT

@pytest.fixture
def profile():
    return {
        "genres":    {878: 0.6, 28: 0.4},
        "directors": {525: 0.1},
        "actors":    {6193: 0.2},
    }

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

def test_score_matches_profile(profile):
    movie = {"genre_ids": [878, 35], "director_ids": [525], "actor_ids": [999]}

    expected = 0.6 * GENRE_WEIGHT + 0.1 * DIRECTOR_WEIGHT # actor 999 not in profile
    assert score(movie, profile) == pytest.approx(expected)

def test_score_no_overlap_is_zero(profile):
    movie = {"genre_ids": [18, 35], "director_ids": [9339], "actor_ids": [999]}

    assert score(movie, profile) == 0

def test_score_prefers_better_match(profile):
    better = {"genre_ids": [28, 35], "director_ids": [525], "actor_ids": [6193]}
    worse = {"genre_ids": [878, 35], "director_ids": [525], "actor_ids": [999]}

    assert  score(better, profile) > score(worse, profile)

def test_score_empty_id_lists_is_zero(profile):
    movie = {"genre_ids": [], "director_ids": [], "actor_ids": []}

    assert score(movie, profile) == 0

def test_score_weights_matter():
    profile = {
        "genres":    {28: 0.1},
        "directors": {525: 0.1},
        "actors":    { },
    }

    director_match = {"genre_ids": [18, 35], "director_ids": [525], "actor_ids": [999]}
    genre_match = {"genre_ids": [28, 35], "director_ids": [9339], "actor_ids": [999]}

    assert score(director_match, profile) > score(genre_match, profile)

def test_weights_are_as_designed():
    assert (GENRE_WEIGHT, DIRECTOR_WEIGHT, ACTOR_WEIGHT) == (1.0, 3.0, 1.5)