import psycopg
import os
from dotenv import load_dotenv

load_dotenv()

POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")

def save_movie(details):
    connection = psycopg.connect(host="localhost", port=5432, user="radar", dbname="radar", password=POSTGRES_PASSWORD)

    with connection:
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

if __name__ == "__main__":
    from tmdb import get_movie_details
    save_movie(get_movie_details(27205))
