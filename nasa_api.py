# nasa_api.py
import requests
from datetime import datetime, timedelta
import json

class NASASpaceExplorer:
    def __init__(self, api_key="Your_Api_KEY"):
        """
        Initialize NASA Space Explorer
        Get your free API key from: https://api.nasa.gov/
        """
        self.api_key = api_key
        self.base_url = "https://api.nasa.gov"
        
    def get_mars_rover_photos(self, sol=1000, camera="FHAZ", rover="curiosity"):
        """Get Mars Rover photos"""
        url = f"{self.base_url}/mars-photos/api/v1/rovers/{rover}/photos"
        params = {
            'sol': sol,
            'camera': camera,
            'api_key': self.api_key
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            return response.json().get('photos', [])[:5]  # Limit to 5 photos
        except Exception as e:
            print(f"Error fetching Mars rover data: {e}")
            return []
    
    def get_near_earth_objects(self, days=7):
        """Get Near Earth Objects (Asteroids)"""
        start_date = datetime.now().strftime('%Y-%m-%d')
        end_date = (datetime.now() + timedelta(days=days)).strftime('%Y-%m-%d')
        
        url = f"{self.base_url}/neo/rest/v1/feed"
        params = {
            'start_date': start_date,
            'end_date': end_date,
            'api_key': self.api_key
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            return response.json().get('near_earth_objects', {})
        except Exception as e:
            print(f"Error fetching NEO data: {e}")
            return {}
    
    def get_apod(self):
        """Get Astronomy Picture of the Day"""
        url = f"{self.base_url}/planetary/apod"
        params = {'api_key': self.api_key}
        
        try:
            response = requests.get(url, params=params, timeout=10)
            return response.json()
        except Exception as e:
            print(f"Error fetching APOD: {e}")
            return {}
    
    def get_iss_location(self):
        """Get current ISS location"""
        try:
            response = requests.get("http://api.open-notify.org/iss-now.json", timeout=10)
            return response.json()
        except Exception as e:
            print(f"Error fetching ISS location: {e}")
            return {}