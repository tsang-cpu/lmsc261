import json
import requests


def format_and_print(data, min, max):
    art_data = data['data']

    for d in art_data:
        date_start = d.get("date_start")
        date_end = d.get("date_end")

        if date_start <= max and date_end >= min:
            print(f"{d.get('title', 'Untitled')} - "
                  f"{d.get('artist_display', 'Unknown artist')} "
                  f"({d.get('date_display', 'Date unknown')})")


search_term = input("What would you like to search? ")
min_year = int(input("What's the minimum year you'd like to search? "))
max_year = int(input("What's the maximum year you'd like to search? "))

headers = {
    "AIC-User-Agent": "museum-crawler (your_email@berklee.edu)",
    "User-Agent": "museum-crawler (your_email@berklee.edu)",
}
params = {
    "q": search_term,
    "fields": "title,artist_display,date_display,date_start,date_end",
    "limit": 5,
}

response = requests.get(
    "https://api.artic.edu/api/v1/artworks/search",
    params=params,
    headers=headers,
)

format_and_print(response.json(), min_year, max_year)
