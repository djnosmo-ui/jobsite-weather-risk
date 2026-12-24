# v1.0.0: First release

## First release (`v1.0.0`)

**Jobsite Weather Risk** checks the 7-day forecast for a construction jobsite, so you can spot days when wind, rain or cold could delay work like crane lifts and concrete pours.

### Use It Now (No Install)

Click the copy button in the corner of the box, paste it into a new chat in ChatGPT, Claude, Gemini or another AI app that can search the web, and send. It asks a few setup questions, then checks your site's forecast and flags risky days.

```text
{{PROMPT}}
```

**Tested in ChatGPT, Claude and Gemini** in December 2026. With the Open-Meteo forecast, all three got every day's numbers and flags right in a 7-day test. Some AI apps can't open the weather link, and other sources may leave out wind gusts, which matter most for cranes. When that happens, the prompt has your AI app give you a link to open, copy and paste. AI apps can misread numbers, so check the forecast before you rely on it.

### Or Run the Python Script

The script prints the next 7 days of peak wind gusts and rainfall straight from the weather service. It doesn't flag risky days yet.

1. Download `jobsite-weather-risk.zip` below and unzip it.
2. Open Terminal in that folder and run `python3 forecast.py`.
3. Answer its two setup questions.

### Good to Know
- A planning aid and learning project, not a safety tool. Always follow your site's own weather procedures and equipment limits.
- Weather data from [Open-Meteo](https://open-meteo.com/), free for non-commercial use.
- Built with Claude. MIT license.
