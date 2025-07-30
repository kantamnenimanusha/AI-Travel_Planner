# planner.py

import requests
from datetime import timedelta
import os
from dotenv import load_dotenv

# Load OpenRouter API key
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

def generate_itinerary(destination, days, start_date):
    prompt = (
    f"Create a detailed {days}-day travel itinerary for a trip to {destination}, "
    f"starting on {start_date.strftime('%B %d, %Y')}. "
    f"Include sightseeing recommendations, daily plans, local food, and cultural tips."

    )

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "HTTP-Referer": "https://your-app-name",  # Replace with your actual app or repo link
        "Content-Type": "application/json",
    }

    body = {
        "model": "openai/gpt-3.5-turbo",  # You can switch to other models like 'mistralai/mistral-7b-instruct'
        "messages": [{"role": "user", "content": prompt}]
    }

    try:
        response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=body)
        response.raise_for_status()
        reply = response.json()["choices"][0]["message"]["content"].strip()
        return split_into_days(reply, days, start_date)
    except Exception as e:
        return {"Error": f"\u26a0\ufe0f Failed to generate itinerary: {str(e)}"}

def split_into_days(text, days, start_date):
    lines = text.split("\n")
    itinerary = {}
    current_day = ""
    day_count = 0

    for line in lines:
        if line.lower().startswith("day") and day_count < days:
            current_day = f"Day {day_count + 1} – {(start_date + timedelta(days=day_count)).strftime('%A, %b %d')}"
            itinerary[current_day] = line + "\n"
            day_count += 1
        elif current_day:
            itinerary[current_day] += line + "\n"

    return itinerary