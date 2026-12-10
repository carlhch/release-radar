import pytest
from scoring import build_profile, score, select_to_notify, GENRE_WEIGHT, DIRECTOR_WEIGHT, ACTOR_WEIGHT

@pytest.fixture
def profile():
    return {
        "genres":    {878: 0.6, 28: 0.4},
        "directors": {525: 0.1},
        "actors":    {6193: 0.2},
    }

@pytest.fixture
def scores():
    return [
    {"tmdb_id": 101, "title": "Movie A", "score": 3.1, "notified_at": None},
    {"tmdb_id": 102, "title": "Movie B", "score": 2.5, "notified_at": "2026-12-01 10:00"},
    {"tmdb_id": 103, "title": "Movie C", "score": 0.8, "notified_at": None},
    {"tmdb_id": 104, "title": "Movie D", "score": 2.0, "notified_at": None},
]


def row(tmdb_id, score, notified_at=None):
    return {"tmdb_id": tmdb_id, "title": f"Movie {tmdb_id}", "score": score, "notified_at": notified_at}

def ids(result):
    return [m["tmdb_id"] for m in result]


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

def test_select_to_notify_notifies(scores):
    result = select_to_notify(scores, threshold=2.0)
    assert ids(result) == [101, 104]

def test_select_to_notify_skips_already_notified():
    result = select_to_notify([row(1, 3.0, "2026-12-01")], threshold=2.0)
    assert ids(result) == []

def test_select_to_notify_skips_low_score():
    result = select_to_notify([row(1, 1.9)], threshold=2.0)
    assert ids(result) == []

def test_select_to_notify_includes_exact_threshold():
    result = select_to_notify([row(1, 2.0)], threshold=2.0)
    assert ids(result) == [1]

def test_select_to_notify_empty_input():
    result = select_to_notify([], threshold=2.0)
    assert ids(result) == []

def test_select_to_notify_sorts_best_first():
    result = select_to_notify([row(1, 2.5), row(2, 4.0), row(3, 3.0)], threshold=2.0)
    assert ids(result) == [2, 3, 1]

def test_select_to_notify_does_not_modify_input():
    scores = [row(1, 2.5), row(2, 4.0)]
    select_to_notify(scores, threshold=2.0)
    assert ids(scores) == [1, 2]