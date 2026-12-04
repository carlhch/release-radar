import requests
import os
from dotenv import load_dotenv

load_dotenv()

tmdb_token = os.getenv('TMDB_TOKEN')

def search_movies(query):

    url = "https://api.themoviedb.org/3/search/movie"
    headers = {
        "Authorization": f"Bearer {tmdb_token}"
    }

    response = requests.get(url, headers=headers, params={"query": query}, timeout=10)
    response.raise_for_status()

    data = response.json()
    results = data['results']   
    by_popularity = sorted(results, key=lambda m: m['popularity'], reverse=True)

    ordered_movies = []
    for movie in by_popularity:
        ordered_movies.append((movie['id'],
                                movie['title'],
                                movie.get('release_date') or 'unknown'
                            ))

    return ordered_movies

if __name__ == "__main__":
    query = input("Search for: ")
    for movie_id, title, release_date in search_movies(query):
        print(movie_id, title, release_date)