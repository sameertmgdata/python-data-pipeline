import requests 
import json
from datetime import datetime 
from pathlib import Path

# Storing the URL for future proofing 
BASE_URL = "https://archive-api.open-meteo.com/v1/archive"

# Defining what data we want the API to return
PARAMS = {
    "latitude": 27.7172,   # Kathmandu latitude
    "longitude": 85.3240,  # Kathmandu longitude
    "start_date": "2020-01-01",
    "end_date": "2020-12-31",
    "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
    "timezone": "auto"
}

# Defining the raw folder name
RAW_DATA_DIR = Path("data/raw")

# fetches data from the API, checks the HTTP status code, 
# and returns the parsed response as a Python dictionary.
def fetch_weather_data():
    # makes a GET request to the API 
    response = requests.get(BASE_URL, params=PARAMS)
    # defensive programming for checking if we received response from the API or not
    if response.status_code != 200:
        raise Exception(
            f"API request failed with status code {response.status_code}"
        )
    # takes the JSON text from response and converts it into python dict then returns it 
    return response.json()

def save_raw_data(data):
    # creates the parent folder if it does not exist otherwise it does not and avoids crash
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    
    # creates a unique timestamp for creating unique filenames
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # creates a file with the timestamp
    filename = RAW_DATA_DIR / f"open_meteo_raw_{timestamp}.json"
    
    # if the file does not exist python creates it else overwrites the file
    with open(filename, "w", encoding="utf-8") as file:
        # take the data convert it into json format and writes it into the file using the handle and 
        # format it with 2-space indentation
        # this is called serialization
        json.dump(data, file, indent=2)
        # file closes automatically as we used with open(filename, "w", encoding="utf-8") as file:
        
    print(f"Raw data saved to: {filename}")

# controlling the order of operations 
def main():
    weather_data = fetch_weather_data()
    save_raw_data(weather_data)
    
# will only run the file if executed directly 
if __name__ == "__main__":
    main()