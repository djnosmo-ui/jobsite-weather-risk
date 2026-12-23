# Step 2: get a jobsite's 7-day forecast from a free weather API and print it.
# Uses only Python's built-in libraries, so there's nothing to install.
# Run it from Terminal with:  python3 forecast.py

import json
import urllib.parse
import urllib.request

# Where the jobsite is. Change these to any site you like.
SITE_NAME = "Downtown Chicago"
LATITUDE = 41.88
LONGITUDE = -87.63

# The endpoint: the address we're asking.
ENDPOINT = "https://api.open-meteo.com/v1/forecast"

# The parameters: what we're asking for, and in which units.
params = {
    "latitude": LATITUDE,
    "longitude": LONGITUDE,
    "daily": "wind_gusts_10m_max,precipitation_sum",
    "wind_speed_unit": "mph",
    "precipitation_unit": "inch",
    "timezone": "America/Chicago",
}

# Put the endpoint and parameters together into one link,
# the same kind of link you opened in your browser in step 1.
url = ENDPOINT + "?" + urllib.parse.urlencode(params)

# Make the API call and turn the JSON answer into Python data.
with urllib.request.urlopen(url, timeout=30) as response:
    data = json.load(response)

# The answer has three matching lists: dates, wind gusts and rain.
daily = data["daily"]
dates = daily["time"]
gusts = daily["wind_gusts_10m_max"]
rain = daily["precipitation_sum"]

print(f"7-day forecast for {SITE_NAME}")
print("Date          Max gust (mph)   Rain (in)")
for date, gust, inches in zip(dates, gusts, rain):
    print(f"{date}    {gust:>10.0f}       {inches:>8.2f}")
