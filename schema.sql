CREATE TABLE IF NOT EXISTS movies (
    tmdb_id             INTEGER PRIMARY KEY,
    title               TEXT NOT NULL,
    release_date        DATE,
    overview            TEXT,
    genre_ids           INTEGER[] NOT NULL DEFAULT '{}',
    director_ids        INTEGER[] NOT NULL DEFAULT '{}',
    actor_ids           INTEGER[] NOT NULL DEFAULT '{}',
    fetched_at          TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS liked_movies (
    tmdb_id             INTEGER PRIMARY KEY REFERENCES movies(tmdb_id),
    added_at            TIMESTAMPTZ NOT NULL DEFAULT now()
);