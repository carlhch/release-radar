import requests
import os
from dotenv import load_dotenv
import datetime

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

def norwegian_release_date(data):
    dates = [
        release["release_date"][:10]
        for country in data["release_dates"]["results"]
        if country["iso_3166_1"] == "NO"
        for release in country["release_dates"]
        if release["type"] == 3
    ]
    return min(dates, default=None)

def get_movie_details(tmdb_id):

    url = f"https://api.themoviedb.org/3/movie/{tmdb_id}"

    response = requests.get(url, headers=HEADERS, params={"append_to_response": "credits,release_dates"}, timeout=10)
    response.raise_for_status()

    data = response.json()
    details = {
        "tmdb_id":      tmdb_id,
        "title":        data["title"],
        "release_date": norwegian_release_date(data),
        "overview":     data.get("overview") or None,
        "genre_ids":    [genre["id"] for genre in data["genres"]],
        "director_ids": [person["id"] for person in data["credits"]["crew"] if person["job"] == "Director"],
        "actor_ids":    [person["id"] for person in data["credits"]["cast"][:5]]
    }
    return details

def discover_upcoming():

    url = "https://api.themoviedb.org/3/discover/movie"
    today = datetime.date.today()

    response = requests.get(url, headers=HEADERS, params={
        "region": "NO",
        "with_release_type": 3,
        "release_date.gte": today.isoformat(),
        "release_date.lte": (today + datetime.timedelta(days=90)).isoformat(),
        "sort_by": "popularity.desc",
        "page": 1
        },
        timeout=10)
    response.raise_for_status()

    data = response.json()
    
    return [movie["id"] for movie in data["results"]]


if __name__ == "__main__":
    
    print(search_movies("into the spiderverse"))
