# Jobsite Weather Risk

Checks the weather forecast for a construction jobsite and flags days when wind or rain could delay work like crane lifts and concrete pours.

I'm building this one step at a time to learn APIs, Python and AI agents, and sharing what I learn along the way.

## Why it matters

Wind can stop crane lifts and steel work, and rain can push back a concrete pour or roofing. The forecast is free and public, so a small script can spot those days early enough to plan around them.

## Progress

- [ ] Step 1: Call a weather API from the browser
- [ ] Step 2: Call the API from Python and print the forecast (`forecast.py`)
- [ ] Step 3: Add rules that flag risky days
- [ ] Step 4: Have an AI agent run the check and draft a note to the project team

## Try it

You need Python 3, which comes with most Macs. Nothing else to install.

```
python3 forecast.py
```

It prints the next 7 days of peak wind gusts and rainfall. The output looks like this (made-up numbers, first 3 days):

```
7-day forecast for Downtown Chicago
Date          Max gust (mph)   Rain (in)
2027-01-04            18           0.00
2027-01-05            41           0.35
2027-01-06            27           0.02
```

To check a different jobsite, change `SITE_NAME`, `LATITUDE` and `LONGITUDE` at the top of `forecast.py`. If the site is outside US Central time, change `timezone` too.

## How it works

1. **Ask:** the script sends the site's coordinates to the weather API.
2. **Read:** the API answers in JSON, which Python turns into lists of dates, gusts and rainfall.
3. **Print:** it lines those up into one row per day.

## Planned risk rules

Step 3 isn't built yet. These are the starting rules I plan to try. They're placeholders to tune with people from the field, not industry limits.

| Weather | Starting rule | Work it affects |
| :--- | :--- | :--- |
| Wind | over 30 mph | cranes, lifts, steel |
| Rain | over 60% chance | concrete pours, roofing |
| Cold | under 32°F | concrete curing, masonry |

## Data

Weather data from [Open-Meteo](https://open-meteo.com/), a free weather API that needs no key for non-commercial use.

## Disclaimer

A learning project, not a safety tool. Always follow your site's own weather procedures and equipment limits.

## License

[MIT](LICENSE)
