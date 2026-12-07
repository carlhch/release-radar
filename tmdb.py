import requests
import os
from dotenv import load_dotenv

load_dotenv()

TMDB_TOKEN = os.getenv("TMDB_TOKEN")
HEADERS = { "Authorization": f"Bearer {TMDB_TOKEN}" }

def search_movies(query):

    url = "https://api.themoviedb.org/3/search/movie"

    response = requests.get(url, headers=HEADERS, params={"query": query}, timeout=10)
    response.raise_for_status()

    data = response.json()
    results = data["results"]   
    by_popularity = sorted(results, key=lambda m: m["popularity"], reverse=True)

    ordered_movies = []
    for movie in by_popularity:
        ordered_movies.append((movie["id"],
                                movie["title"],
                                movie.get("release_date") or "unknown"
                            ))

    return ordered_movies

def get_movie_details(tmdb_id):

    url = f"https://api.themoviedb.org/3/movie/{tmdb_id}"

    response = requests.get(url, headers=HEADERS, params={"append_to_response": "credits"}, timeout=10)
    response.raise_for_status()

    data = response.json()
    details = {
        "tmdb_id":      tmdb_id,
        "title":        data["title"],
        "release_date": data.get("release_date") or None,
        "overview":     data.get("overview") or None,
        "genre_ids":    [genre["id"] for genre in data["genres"]],
        "director_ids": [person["id"] for person in data["credits"]["crew"] if person["job"] == "Director"],
        "actor_ids":    [person["id"] for person in data["credits"]["cast"][:5]]
    }
    return details

if __name__ == "__main__":
    
    details = get_movie_details(27205)
    print(details)
