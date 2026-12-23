# Step 2: get a jobsite's 7-day forecast from a free weather API and print it.
# Uses only Python's built-in libraries, so there's nothing to install.
# Run it from Terminal with: python3 forecast.py
# The first run asks a few setup questions. To answer them again later, run:
#   python3 forecast.py --setup

import json
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

# The endpoints: the addresses we're asking.
FORECAST_ENDPOINT = "https://api.open-meteo.com/v1/forecast"
SEARCH_ENDPOINT = "https://geocoding-api.open-meteo.com/v1/search"

# Your setup answers are saved in this file, next to the script.
CONFIG_FILE = Path(__file__).with_name("config.json")


def call_api(endpoint, params):
    """Put the endpoint and parameters together into one link, then
    make the API call and turn the JSON answer into Python data."""
    url = endpoint + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.load(response)


def parse_coordinates(text):
    """Turn "41.88, -87.63" into two numbers, or None if it isn't two numbers."""
    try:
        latitude, longitude = [float(part) for part in text.split(",")]
    except ValueError:
        return None
    return latitude, longitude


def ask_location():
    """Keep asking until we have the site's latitude and longitude."""
    while True:
        answer = input("   City or coordinates: ").strip()
        if not answer:
            continue

        coordinates = parse_coordinates(answer)
        if coordinates:
            latitude, longitude = coordinates
            if -90 <= latitude <= 90 and -180 <= longitude <= 180:
                return coordinates
            print("   Those coordinates aren't valid. Latitude goes from -90 to 90 and")
            print("   longitude from -180 to 180, like 41.88, -87.63")
            continue

        # Not coordinates, so look it up as a city. The search wants
        # just the city name, so drop anything after a comma.
        city = answer.split(",")[0].strip()
        places = call_api(SEARCH_ENDPOINT, {"name": city, "count": 5}).get("results", [])
        if not places:
            print("   No match. Try a nearby city, or coordinates like 41.88, -87.63")
            continue

        for number, place in enumerate(places, start=1):
            details = [place["name"], place.get("admin1"), place.get("country")]
            print(f"   {number}. " + ", ".join(part for part in details if part))
        choice = input("   Which one? Enter its number, or press Return to search again: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(places):
            place = places[int(choice) - 1]
            return place["latitude"], place["longitude"]


def run_setup():
    """Talk the user through setup and save their answers."""
    print("Welcome to Jobsite Weather Risk.")
    print("I'm going to ask you 2 quick questions to get it configured.")
    print()
    print("This tool prints the next 7 days of peak wind gusts and rainfall for a")
    print("jobsite, so you can spot days that could delay work. Your answers tell it")
    print("which site to check. They're saved on this computer in config.json, and")
    print("the location is sent to Open-Meteo, the weather service, to get the forecast.")
    print()

    print("1. What should I call this jobsite? This is the name shown on the forecast.")
    site_name = input("   Name (press Return for 'My jobsite'): ").strip() or "My jobsite"
    print()

    print("2. Where is it? Enter a city, or coordinates like 41.88, -87.63 for the exact")
    print("   spot. In Google Maps, right-click the site to see its coordinates.")
    latitude, longitude = ask_location()

    config = {"site_name": site_name, "latitude": latitude, "longitude": longitude}
    CONFIG_FILE.write_text(json.dumps(config, indent=2) + "\n")
    print()
    print("All set. To change your answers later, run: python3 forecast.py --setup")
    print()
    return config


def print_forecast(config):
    """Get the forecast and print one row per day."""
    # The parameters: what we're asking for, and in which units.
    data = call_api(FORECAST_ENDPOINT, {
        "latitude": config["latitude"],
        "longitude": config["longitude"],
        "daily": "wind_gusts_10m_max,precipitation_sum",
        "wind_speed_unit": "mph",
        "precipitation_unit": "inch",
        "timezone": "auto",  # use the jobsite's own time zone
    })

    # The answer has three matching lists: dates, wind gusts and rain.
    daily = data["daily"]
    dates = daily["time"]
    gusts = daily["wind_gusts_10m_max"]
    rain = daily["precipitation_sum"]

    print(f"7-day forecast for {config['site_name']}")
    print("Date       Max gust (mph)  Rain (in)")
    for date, gust, inches in zip(dates, gusts, rain):
        print(f"{date} {gust:>14.0f} {inches:>10.2f}")


if __name__ == "__main__":
    try:
        if "--setup" in sys.argv or not CONFIG_FILE.exists():
            settings = run_setup()
        else:
            settings = json.loads(CONFIG_FILE.read_text())
        print_forecast(settings)
    except urllib.error.HTTPError as error:
        # We reached the service, but it answered with an error.
        print()
        if error.code == 429:
            print("The weather service has had too many requests from your internet")
            print("connection. Wait a while and try again. If it hit the daily limit,")
            print("try again tomorrow.")
        else:
            print(f"The weather service returned an error: {error.code} {error.reason}")
            print("Try again in a few minutes.")
        sys.exit(1)
    except urllib.error.URLError as error:
        print()
        if isinstance(error.reason, ssl.SSLCertVerificationError):
            # Python from python.org needs this one-time step on a Mac.
            print("Python couldn't make a secure connection to the weather service.")
            print("On a Mac, open Applications, then your Python folder, double-click")
            print("'Install Certificates.command', and run this script again.")
        else:
            print(f"Couldn't reach the weather service: {error.reason}")
            print("Check your internet connection and try again.")
        sys.exit(1)
    except (KeyboardInterrupt, EOFError):
        print("\nStopped. Run the script again when you're ready.")
        sys.exit(1)
