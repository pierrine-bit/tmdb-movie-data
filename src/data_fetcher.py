import requests
from concurrent.futures import ThreadPoolExecutor

API_KEY = "PUT_YOUR_REAL_API_KEY"


def fetch_movies_list(pages=5):
    movies = []
    for page in range(1, pages + 1):
        url = f"https://api.themoviedb.org/3/movie/popular?api_key={API_KEY}&page={page}"
        res = requests.get(url).json()
        movies.extend(res.get("results", []))
    return movies


def fetch_movie_details(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&append_to_response=credits"
    return requests.get(url).json()


def fetch_movies_parallel(pages=5):
    base = fetch_movies_list(pages)
    ids = [m["id"] for m in base]

    with ThreadPoolExecutor(max_workers=5):  # reduced to avoid crash
        return list(map(fetch_movie_details, ids))