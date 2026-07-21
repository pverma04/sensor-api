import os
import requests
from dotenv import load_dotenv
from google.transit import gtfs_realtime_pb2

#load API key from .env file, load the NTA GTFS Realtime API
#and print the raw response to test and confirm connection works 
load_dotenv()
api_key = os.getenv("NTA_API_KEY")
api_key_2 = os.getenv("NTA_API_KEY_2") 