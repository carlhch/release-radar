import requests
import os
from dotenv import load_dotenv

load_dotenv()

tmdb_token = os.getenv('TMDB_TOKEN')
url = "https://api.themoviedb.org/3/search/movie"

headers = {
    "Authorization": f"Bearer {tmdb_token}"
}

response = requests.get(url, headers=headers, params={"query": "Inception"})
response.raise_for_status()

data = response.json()
results = data['results']
by_popularity = sorted(results, key=lambda m: m['popularity'], reverse=True)

for movie in by_popularity:
    print(movie['id'], movie['title'], movie.get('release_date') or 'unknown')