import os
import requests
from dotenv import load_dotenv
from google.transit import gtfs_realtime_pb2

#load API key from .env file, load the NTA GTFS Realtime API
#and print the raw response to test and confirm connection works 
load_dotenv()
api_key = os.getenv("NTA_API_KEY")

url = "https://api.nationaltransport.ie/gtfsr/v2/gtfsr"
headers = {"x-api-key": api_key}

response = requests.get(url, headers=headers)

print(response.status_code)
#print(response.text[:500])

feed = gtfs_realtime_pb2.FeedMessage()
feed.ParseFromString(response.content)

print("Number of entities in the feed:", len(feed.entity))
print("First entity:", feed.entity[0])