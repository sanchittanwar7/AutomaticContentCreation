# main.py
from travel_short_video_bot import poi_media_fetcher
from travel_short_video_bot.trending_city_poi_scraper import get_trending_city_data
from travel_short_video_bot.short_video_maker import create_short_video

def main():
    city_data = get_trending_city_data("London", "Landmarks and Outdoors")
    media_dict = poi_media_fetcher.fetch_media_for_pois(city_data['points_of_interest'], 1)
    create_short_video(media_dict, "poi_media/final_reel.mp4")
    print(media_dict)


if __name__ == '__main__':
    main()