"""
This file will take a city and turn it into a list of nearby panera bread locations.
This will be done using an API call with a city and a data set using a google/places/textsearc
 API method 
  - this will give me the address and the longitude and latitude
where the input will be the city and the dataframe of all panera bread locations and the
respone will be AI's response (4 closest locations)

this response includes the address which will be used to create a list and the coordinates which will
be added to a map
the responses will be cached so only one api call per city is required


Those four locations will be converted to lon and lats and shown on a folium map for the user
this is going to be written as a function and called on the respose of the first function in the 
dashboard


"""

from linecache import cache

import requests
import json
import os
import re
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("CENT_API_KEY")

def api_call(city)->dict:
    """
    This function calls the google places API for the city and returns the locations of panera in that city. Each response is recorded
    in the geo folder in the cache folder. The function checks the folder first before calling the API and stores the response there. 
    """
    city = city.lower()
    os.makedirs("cache/geo", exist_ok=True)
    cache_file = f"cache/geo/{city}.json"
    if os.path.exists(cache_file):
        with open(cache_file) as f:
            locations = json.load(f)
    else:
      params = {"query": f"panera bread in {city}"}
      headers ={"X-API-KEY": api_key}
      url = f"https://portal.app.cent-su.org/api/google/places/textsearch"
      response = requests.get(url, headers=headers, params=params)
      response.raise_for_status()
      locations = response.json()
      with open(cache_file, "w") as f:
          json.dump(locations, f)
    return locations

    
def extract_locations(locations:dict) -> dict:
    """
    This function takes the response from the api call, where that it be a cache hit or a cache miss and extracts the top four
    panera bread locations for the requested city. This function will return a dictionary with the address for the user and the 
    longititude and latitude for the Folium map that will show those locations. 
    """
    result = {}
    for i in range(4):
        address = locations['results'][i]['formatted_address']
        lat = locations['results'][i]['geometry']['location']['lat']
        lon = locations['results'][i]['geometry']['location']['lng']
        row = {"address": address, "lat": lat, "lon": lon}
        result[i] = row
    print("Extracted locations")
    return result


if __name__ == "__main__":
    
   syracuse = api_call("syracuse")
   locations = extract_locations(syracuse)
   print(locations)