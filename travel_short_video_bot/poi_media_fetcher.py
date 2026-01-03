# poi_media_fetcher.py
import shutil
import requests
import time
import os

# Replace with your API keys
PEXELS_API_KEY = "Vm8mBnyqJ2gXCPtC5hrFyxeJ6cEYgEte1YinwdueGBav7saF96Vyn1LF"
UNSPLASH_ACCESS_KEY = "bWLLaLnBTyiSVZebEhCPjd5ia-GVAaB9_hjul-rsPUE"

# Headers for Pexels
PEXELS_HEADERS = {
    "Authorization": PEXELS_API_KEY
}

# Search Pexels Images
def search_pexels_images(query, per_page=3):
    url = f"https://api.pexels.com/v1/search?query={query}&per_page={per_page}&orientation=portrait"
    res = requests.get(url, headers=PEXELS_HEADERS)
    if res.status_code == 200:
        data = res.json()
        photos = [photo['src']['original'] for photo in data.get('photos', [])]
        return photos
    else:
        print(f"Pexels image error for '{query}': {res.status_code}")
        return []

# Download media file
def download_media(url, save_path):
    try:
        response = requests.get(url, stream=True)
        if response.status_code == 200:
            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
            print(f"✅ Saved: {save_path}")
        else:
            print(f"❌ Failed to download {url} - Status code: {response.status_code}")
    except Exception as e:
        print(f"❌ Error downloading {url}: {e}")

# Fetch images for POIs
def fetch_media_for_pois(pois, per_page, download_dir='poi_media'):
    os.makedirs(download_dir, exist_ok=True)
    media_dict = {}

    for poi in pois:
        query = poi['name']
        print(f"\n🔍 Fetching media for: {query}")

        images = search_pexels_images(query, per_page)

        poi_dir = os.path.join(download_dir, query.replace(" ", "_"))
        if os.path.exists(poi_dir):
            shutil.rmtree(poi_dir)
        os.makedirs(poi_dir, exist_ok=True)

        media_dict[query] = {"images": []}

        # Download images
        for i, img_url in enumerate(images):
            ext = img_url.split(".")[-1].split("?")[0]
            filename = f"{query.replace(' ', '_')}_image_{i + 1}.{ext}"
            save_path = os.path.join(poi_dir, filename)
            download_media(img_url, save_path)
            media_dict[query]['images'].append(save_path)

        time.sleep(1)  # Rate limiting

    return media_dict

# Example usage
if __name__ == '__main__':
    sample_pois = [
        {"name": "Eiffel Tower"},
        {"name": "Colosseum"},
        {"name": "Tokyo Tower"}
    ]

    media_results = fetch_media_for_pois(sample_pois, 1)
    for place, media in media_results.items():
        print(f"\n📍 {place}:")
        print("  Images:")
        for url in media['images']:
            print(f"    {url}")