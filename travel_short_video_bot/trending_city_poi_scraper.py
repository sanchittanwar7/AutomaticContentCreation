# trending_city_poi_scraper.py
import random
import requests

# ---------- CONFIG ----------
GEONAMES_USERNAME = 'sanchittanwar7_work'  # Replace with your GeoNames username
FOURSQUARE_API_KEY = 'MGOU4HLSLJW45WI1LIJCOVIKFI1EWHVZHDGX3FRRJCBPEZOK'  # Replace with your Foursquare API key

# ---------- 1. Pick a trending city ----------
TRENDING_CITIES = [
    "Rome", "Tokyo", "Barcelona", "Paris", "Bangkok",
    "New York", "Istanbul", "Lisbon", "Dubai", "Prague"
]

def pick_trending_city():
    return random.choice(TRENDING_CITIES)

# ---------- 2. Get coordinates using GeoNames ----------
def get_city_coordinates(city):
    url = f"http://api.geonames.org/searchJSON?q={city}&maxRows=1&username={GEONAMES_USERNAME}"
    res = requests.get(url)
    data = res.json()
    if data.get("geonames"):
        loc = data['geonames'][0]
        return float(loc['lat']), float(loc['lng'])
    else:
        return None, None

# ---------- 3. Get POIs using Foursquare Places API ----------
def get_foursquare_pois(lat, lon, category,limit=5):
    # Load category mapping from personalization-apis-movement-sdk-categories.json and pick relevant Category IDs
    import json
    category_ids = []
    try:
        import os
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        categories_path = os.path.join(repo_root, "personalization-apis-movement-sdk-categories.json")
        with open(categories_path, "r", encoding="utf-8") as f:
            categories_data = json.load(f)
            for cat in categories_data:
                label = [s.lower() for s in cat.get("Category Label", [])]
                if category.lower() in label:
                    category_id = cat.get("Category ID")
                    if category_id:
                        category_ids.append(category_id)
    except Exception as e:
        print(f"Error loading categories: {e}")
        category_ids = []

    # If no category_ids found, fallback to default tourist attractions
    if not category_ids:
        category_ids = ["4bf58dd8d48988d153941735"]
    
    if len(category_ids) > 5:
        category_ids = category_ids[:5]
    category_ids_str = ",".join(category_ids)
    url = f"https://places-api.foursquare.com/places/search"
    headers = {
        "Authorization": f"Bearer {FOURSQUARE_API_KEY}",
        "accept": "application/json",
        "X-Places-Api-Version": "2025-06-17"
    }
    params = {
        "ll": f"{lat},{lon}",
        "limit": limit,
        "fsq_category_ids": category_ids_str,  # Tourist Attractions
        "sort": "rating"
    }
    res = requests.get(url, headers=headers, params=params)
    pois = []
    if res.status_code == 200:
        data = res.json()
        for place in data.get("results", []):
            pois.append({
                "name": place.get("name"),
                "description": [cat.get("name", "") for cat in place.get("categories", [])],
                "latitude": place.get("latitude"),
                "longitude": place.get("longitude")
            })
    else:
        print(f"Foursquare API error: {res.status_code}")
    return pois

# ---------- 4. Wrapper ----------
def get_trending_city_data(city, category):
    lat, lon = get_city_coordinates(city)
    pois = get_foursquare_pois(lat, lon, category) if lat and lon else []
    return {
        "city": city,
        "latitude": lat,
        "longitude": lon,
        "points_of_interest": pois
    }

# ---------- Test Run ----------
if __name__ == "__main__":
    category = "Bridge"
    city = pick_trending_city()
    data = get_trending_city_data(city, category)
    print("\n--- Trending City Data ---")
    print(f"City: {city} ({data['latitude']}, {data['longitude']})")
    for i, poi in enumerate(data['points_of_interest'], 1):
        print(f"\n{i}. {poi['name']}\n   {poi['description']}\n   Lat: {poi['latitude']}, Lon: {poi['longitude']}")