# Build a Weather Bot in Python (50 Lines, No API Key)

A Telegram weather bot using Open-Meteo API. Get daily weather forecasts sent to your phone — zero cost, zero API keys for weather data.

## What It Does

Every time you run it, you get a formatted weather report in Telegram:

```
☀️ Weather in London

🌡️ Temperature: 18°C
💧 Humidity: 65%
💨 Wind: 12 km/h

3-Day Forecast:

🌤️ 2026-03-25: 12°C — 19°C
🌧️ 2026-03-26: 10°C — 15°C | 🌧️ 3.2mm
⛅ 2026-03-27: 11°C — 17°C
```

## Setup (5 minutes)

### 1. Create a Telegram Bot
- Message [@BotFather](https://t.me/BotFather) on Telegram
- Send `/newbot` and follow the prompts
- Copy the bot token

### 2. Get Your Chat ID
- Message [@userinfobot](https://t.me/userinfobot) on Telegram
- Copy the `Id` number

### 3. Run the Bot

```bash
git clone https://github.com/spinov001-art/build-weather-bot.git
cd build-weather-bot

export TELEGRAM_BOT_TOKEN="your_token_here"
export TELEGRAM_CHAT_ID="your_chat_id"
export WEATHER_CITY="london"  # or: new_york, tokyo, paris, berlin, moscow, sydney, san_francisco

python weather_bot.py
```

### 4. Automate with Cron (Optional)

Get weather every morning at 7 AM:

```bash
# Edit crontab
crontab -e

# Add this line (adjust path)
0 7 * * * cd /path/to/build-weather-bot && TELEGRAM_BOT_TOKEN=xxx TELEGRAM_CHAT_ID=yyy python weather_bot.py
```

Or use GitHub Actions for free cloud hosting — see `.github/workflows/` (coming soon).

## How It Works

1. **Open-Meteo API** provides free weather data (no key, no signup)
2. **Telegram Bot API** sends the formatted message to your phone
3. **Zero dependencies** — uses only Python standard library

## Supported Cities

London, New York, Tokyo, Paris, Berlin, Moscow, Sydney, San Francisco.

Want a custom city? Use latitude/longitude:
```python
from weather_bot import get_weather
message = get_weather(lat=48.8566, lon=2.3522, city_name="Paris")
```

## Related Projects

- [awesome-no-auth-apis](https://github.com/spinov001-art/awesome-no-auth-apis) — 50+ free APIs
- [python-reddit-api](https://github.com/spinov001-art/python-reddit-api) — Reddit data without API key
- [python-hn-api](https://github.com/spinov001-art/python-hn-api) — Hacker News data client

## License

MIT
