import psycopg
from psycopg.rows import dict_row
import os
from dotenv import load_dotenv

load_dotenv()

POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")

def get_connection():
    return psycopg.connect(host="localhost", port=5432, user="radar", dbname="radar", password=POSTGRES_PASSWORD)

def save_movie(details):

    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(""" INSERT INTO movies (tmdb_id, title, release_date, overview, genre_ids, director_ids, actor_ids)
                            VALUES (%s, %s, %s, %s, %s, %s, %s)
                            ON CONFLICT (tmdb_id) DO NOTHING
                            """,
                            (details["tmdb_id"], 
                            details["title"], 
                            details["release_date"], 
                            details["overview"], 
                            details["genre_ids"], 
                            details["director_ids"], 
                            details["actor_ids"]))

def like_movie(tmdb_id):

    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute("INSERT INTO liked_movies (tmdb_id) VALUES (%s) ON CONFLICT (tmdb_id) DO NOTHING", (tmdb_id,))

def get_liked_movies():
    
    with get_connection() as connection:
        with connection.cursor(row_factory=dict_row) as cursor:

            cursor.execute("SELECT m.tmdb_id, m.title, m.genre_ids, m.director_ids, m.actor_ids, m.overview "
                           "FROM liked_movies lm JOIN movies m ON m.tmdb_id = lm.tmdb_id ORDER BY lm.added_at")
            return cursor.fetchall()

def save_score(tmdb_id, score):

    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute("INSERT INTO upcoming_scores (tmdb_id, score) "
            "VALUES (%s, %s) "
            "ON CONFLICT (tmdb_id) DO UPDATE "
            "SET score = EXCLUDED.score, scored_at = now()",
            (tmdb_id, score))

if __name__ == "__main__":
    print(get_liked_movies()[0])
