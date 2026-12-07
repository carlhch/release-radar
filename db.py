import psycopg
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

    connection.close()

def like_movie(tmdb_id):

    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute("INSERT INTO liked_movies (tmdb_id) VALUES (%s) ON CONFLICT (tmdb_id) DO NOTHING", (tmdb_id,))

    connection.close()

def get_liked_movies():
    
    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute("SELECT m.tmdb_id, m.title, m.genre_ids, m.director_ids, m.actor_ids "
                           "FROM liked_movies 1 JOIN movies m ON m.tmdb_id = 1.tmdb_id")
            rows = cursor.fetchall()

if __name__ == "__main__":
    from tmdb import get_movie_details
    save_movie(get_movie_details(27205))
