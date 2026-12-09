from tmdb import norwegian_release_date

def test_norwegian_release_date_returns_theatrical_date():
    data = {"release_dates": {"results": [
        {"iso_3166_1": "US", "release_dates": [
            {"type": 3, "release_date": "2027-01-29T00:00:00.000Z"},
        ]},
        {"iso_3166_1": "NO", "release_dates": [
            {"type": 4, "release_date": "2027-04-01T00:00:00.000Z"},
            {"type": 3, "release_date": "2027-02-05T00:00:00.000Z"},
        ]},
    ]}}

    assert norwegian_release_date(data) == "2027-02-05"

def test_norwegian_release_date_no_theatrical_date():
    data = {"release_dates": {"results": [
        {"iso_3166_1": "US", "release_dates": [
            {"type": 3, "release_date": "2027-01-29T00:00:00.000Z"},
        ]},
        {"iso_3166_1": "NO", "release_dates": [
            {"type": 4, "release_date": "2027-04-01T00:00:00.000Z"},
        ]},
    ]}}

    assert norwegian_release_date(data) is None

def test_norwegian_release_date_no_norwegian_date():
    data = {"release_dates": {"results": [
        {"iso_3166_1": "US", "release_dates": [
            {"type": 3, "release_date": "2027-01-29T00:00:00.000Z"},
        ]},
    ]}}

    assert norwegian_release_date(data) is None
    
def test_norwegian_release_date_returns_earliest_date():
    data = {"release_dates": {"results": [
        {"iso_3166_1": "US", "release_dates": [
            {"type": 3, "release_date": "2027-01-29T00:00:00.000Z"},
        ]},
        {"iso_3166_1": "NO", "release_dates": [
            {"type": 3, "release_date": "2027-01-01T00:00:00.000Z"},
            {"type": 3, "release_date": "2027-02-05T00:00:00.000Z"},
        ]},
    ]}}

    assert norwegian_release_date(data) == "2027-01-01"
