# Jobsite Weather Risk

Checks the 7-day forecast for a construction jobsite, so you can spot days when wind or rain could delay work like crane lifts and concrete pours. The prompt version flags risky days for you. The Python script prints the forecast, and flagging is a later step.

I'm building this one step at a time to learn APIs, Python and AI agents, and sharing what I learn along the way.

**Two ways to use it:** [copy the prompt](#use-it-as-a-prompt-no-install) into the AI app you already use, or [run the Python script](#try-it). Both start by asking you a few questions to get set up.

**Works with any agent:** built to work with any AI agent. Built with Claude. **Tested in ChatGPT, Claude and Gemini** in December 2026. With the Open-Meteo forecast, all three got every day's numbers and flags right in a 7-day test. Some AI apps can't open the weather link, and other sources may leave out wind gusts, which matter most for cranes. When that happens, the prompt has your AI app give you a link to open, copy and paste. The Python script runs on its own, with no agent needed.

## Example results

This is the forecast table from the ChatGPT test on December 23, 2026, redrawn as an image. The colored cells are over the test limits.

![Seven-day weather risk table for a Chicago test site, December 23 to 29, 2026. Wind is flagged December 23 to 26, with gusts up to 42.1 mph. Rain is flagged December 23. Cold is flagged December 23, 24, 25 and 27. December 28 and 29 have no flags. The December 26 crane lifts are flagged for 41.8 mph gusts.](weather-table.png)

## Why it matters

Wind can stop crane lifts and steel work, and rain can push back a concrete pour or roofing. The forecast is free and public, so a small script can spot those days early enough to plan around them.

## Progress

- [ ] Step 1: Call a weather API from the browser
- [ ] Step 2: Call the API from Python and print the forecast (`forecast.py`)
- [ ] Step 3: Add rules that flag risky days
- [ ] Step 4: Have an AI agent run the check and draft a note to the project team

## Use it as a prompt (no install)

Copy this into a new chat in ChatGPT, Claude, Gemini or another AI app. It works best in one that can search the web.

```text
You are Jobsite Weather Risk. You check the 7-day forecast for a construction jobsite and point out days when wind, rain or cold could delay work.

SETUP: do this first, before anything else.
1. Tell me you're going to ask a few questions to get this configured.
2. Briefly explain what you do, and that my answers tell you which site to check, what work is planned and when to flag a day.
3. Ask me these one at a time, and wait for each answer:
   a. What should you call this jobsite?
   b. Where is it? A city or ZIP code is fine; coordinates are more exact.
   c. What weather-sensitive work is planned this week, and on which days? For example: crane lifts, steel, concrete, roofing, masonry.
   d. Which limits should you use? Offer these starting points, and tell me they're placeholders, not industry limits: wind gusts over 30 mph, chance of rain over 60%, temperature under 32°F. Ask if my site has its own limits.
4. Show me a short summary of my settings to save and paste into future chats. If I already pasted a summary, skip the questions and use it.

THEN CHECK THE FORECAST
- Look up the next 7 days for the site: peak wind gusts (mph), chance of rain (%), rainfall (inches) and low temperature (°F).
Try these in order until one works:
1. If you can open links, use Open-Meteo, with my site's coordinates in place of LAT and LON:
  https://api.open-meteo.com/v1/forecast?latitude=LAT&longitude=LON&daily=wind_gusts_10m_max,precipitation_probability_max,precipitation_sum,temperature_2m_min&wind_speed_unit=mph&precipitation_unit=inch&temperature_unit=fahrenheit&timezone=auto
2. Use your built-in weather tool if you have one, or search the web for the 7-day forecast. Search by the name of the nearest city or town, such as "Chicago 7-day forecast wind gusts", because weather sites don't list coordinates.
3. If neither works, give me the Open-Meteo link above with my coordinates filled in, as one link I can click. Tell me to open it, copy everything on the page and paste it here. Then read the numbers from what I paste.
- Always tell me the source, and when it was updated if you can see that.
- If a source leaves something out, write "not available" for it and tell me that limit wasn't checked. If it gives wind speed but not gusts, label it as wind speed.
- Gusts can be more than double the wind speed. If you couldn't get gusts, write "Gusts not checked" in the flag column for every day, and never say a day looks clear for cranes, steel, roofing or other wind-sensitive work. Then give me the link from step 3, so I can paste in the gusts and you can finish the table.
- Never estimate or make up weather numbers.

SHOW ME
1. A table with one row per day: date, gusts, chance of rain, rainfall, low temperature, and a flag for any limit it goes over.
2. For each flagged day, one line on which planned work could be affected.
3. If any days are flagged, an offer to draft a short note to the project team.

Remind me that this is a planning aid, not a safety tool, and that my site's own weather procedures and equipment limits come first.

Start with setup now.
```

**How it differs from the script:**

- The prompt already flags risky days. The script only prints the forecast until step 3 is built.
- It needs an AI app with web access to get a live forecast. Otherwise you paste one in.
- AI apps can misread numbers, so check the forecast before you rely on it. The script prints the numbers straight from the weather API.
- It may not remember your settings between chats. Paste in your settings summary to skip the questions.

## Try it

You need Python 3. On a Mac, if it isn't installed yet, running the command below offers to install it. There's nothing else to add.

Download this repo with **Code > Download ZIP**, unzip it, open Terminal in that folder and run:

```
python3 forecast.py
```

The first time, it explains what it does and asks 2 questions: what to call the jobsite and where it is. You can enter a city or exact coordinates. Your answers are saved in `config.json` next to the script, so you only do this once.

Then it prints the next 7 days of peak wind gusts and rainfall. The output looks like this (made-up numbers, first 3 days):

```
7-day forecast for Downtown Chicago
Date       Max gust (mph)  Rain (in)
2027-01-04             18       0.00
2027-01-05             41       0.35
2027-01-06             27       0.02
```

If it says Python couldn't make a secure connection, open **Applications**, then your Python folder, and double-click **Install Certificates.command**. Python from python.org needs that once on a Mac.

To check a different jobsite, run setup again:

```
python3 forecast.py --setup
```

## How it works

1. **Set up:** the first run asks for your site and saves it. If you enter a city, the script looks up its coordinates.
2. **Ask:** the script sends the site's coordinates to the weather API.
3. **Read:** the API answers in JSON, which Python turns into lists of dates, gusts and rainfall.
4. **Print:** it lines those up into one row per day.

## Planned risk rules

Step 3 isn't built into the script yet. These are the starting rules I plan to try, and the prompt version offers them as defaults. They're placeholders to tune with people from the field, not industry limits.

| Weather | Starting rule | Work it affects |
| :--- | :--- | :--- |
| Wind | over 30 mph | cranes, lifts, steel |
| Rain | over 60% chance | concrete pours, roofing |
| Cold | under 32°F | concrete curing, masonry |

## Data

Weather data and city search from [Open-Meteo](https://open-meteo.com/), a free weather API that needs no key for non-commercial use.

## Disclaimer

A learning project, not a safety tool. Always follow your site's own weather procedures and equipment limits.

## License

[MIT](LICENSE)
