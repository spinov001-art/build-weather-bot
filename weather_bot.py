"""
Weather Bot — Telegram Notifications with Open-Meteo API
No API keys needed for weather data. Only a Telegram bot token required.

Setup:
1. Create bot with @BotFather on Telegram
2. Get your chat_id from @userinfobot
3. Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID env vars
4. Run: python weather_bot.py
"""

import json
import os
import urllib.request
import ssl
from datetime import datetime


def get_weather(city_lat, city_lon, city_name="Your City"):
    """Fetch weather from Open-Meteo API (free, no key needed)."""
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={city_lat}&longitude={city_lon}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
        f"&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,weather_code"
        f"&timezone=auto&forecast_days=3"
    )
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": "WeatherBot/1.0"})
    data = json.loads(urllib.request.urlopen(req, context=ctx).read())
    
    current = data["current"]
    daily = data["daily"]
    
    # Weather code to emoji mapping
    weather_emoji = {
        0: "☀️", 1: "🌤️", 2: "⛅", 3: "☁️",
        45: "🌫️", 48: "🌫️",
        51: "🌦️", 53: "🌦️", 55: "🌧️",
        61: "🌧️", 63: "🌧️", 65: "🌧️",
        71: "🌨️", 73: "🌨️", 75: "🌨️",
        80: "🌧️", 81: "🌧️", 82: "🌧️",
        95: "⛈️", 96: "⛈️", 99: "⛈️",
    }
    
    emoji = weather_emoji.get(current["weather_code"], "🌡️")
    
    message = f"""{emoji} *Weather in {city_name}*

🌡️ Temperature: {current['temperature_2m']}°C
💧 Humidity: {current['relative_humidity_2m']}%
💨 Wind: {current['wind_speed_10m']} km/h

*3-Day Forecast:*
"""
    for i in range(3):
        day_emoji = weather_emoji.get(daily["weather_code"][i], "🌡️")
        date = daily["time"][i]
        hi = daily["temperature_2m_max"][i]
        lo = daily["temperature_2m_min"][i]
        rain = daily["precipitation_sum"][i]
        message += f"\n{day_emoji} {date}: {lo}°C — {hi}°C"
        if rain > 0:
            message += f" | 🌧️ {rain}mm"
    
    return message


def send_telegram(text, bot_token, chat_id):
    """Send message via Telegram Bot API."""
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    data = json.dumps({
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "Markdown"
    }).encode("utf-8")
    
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, data=data, headers={
        "Content-Type": "application/json",
        "User-Agent": "WeatherBot/1.0"
    })
    resp = urllib.request.urlopen(req, context=ctx)
    return json.loads(resp.read())


# Popular cities coordinates
CITIES = {
    "london": (51.5074, -0.1278),
    "new_york": (40.7128, -74.0060),
    "tokyo": (35.6762, 139.6503),
    "paris": (48.8566, 2.3522),
    "berlin": (52.5200, 13.4050),
    "moscow": (55.7558, 37.6173),
    "sydney": (-33.8688, 151.2093),
    "san_francisco": (37.7749, -122.4194),
}


if __name__ == "__main__":
    # Configuration
    BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
    CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")
    CITY = os.environ.get("WEATHER_CITY", "london")
    
    lat, lon = CITIES.get(CITY.lower(), CITIES["london"])
    city_name = CITY.replace("_", " ").title()
    
    message = get_weather(lat, lon, city_name)
    print(message)
    
    if BOT_TOKEN and CHAT_ID:
        result = send_telegram(message, BOT_TOKEN, CHAT_ID)
        print(f"\n✅ Sent to Telegram! Message ID: {result['result']['message_id']}")
    else:
        print("\n⚠️ Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID to send via Telegram")
        print("  export TELEGRAM_BOT_TOKEN='your_token'")
        print("  export TELEGRAM_CHAT_ID='your_chat_id'")
