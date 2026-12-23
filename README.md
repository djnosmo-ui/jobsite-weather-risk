# Jobsite Weather Risk

Checks the weather forecast for a construction jobsite and flags days when wind or rain could delay work like crane lifts and concrete pours.

I'm building this one step at a time to learn APIs, Python and AI agents, and sharing what I learn along the way.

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

To check a different jobsite, change `SITE_NAME`, `LATITUDE` and `LONGITUDE` at the top of `forecast.py`.

## Data

Weather data from [Open-Meteo](https://open-meteo.com/), a free weather API that needs no key for non-commercial use.

## Disclaimer

A learning project, not a safety tool. Always follow your site's own weather procedures and equipment limits.
