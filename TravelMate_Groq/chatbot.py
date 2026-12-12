
"""
TRAVELMATE - Worldwide AI Travel Assistant

1) Install: python -m pip install -r requirements.txt
2) Get an API key: https://console.groq.com/keys
3) Add the key to .env as GROQ_API_KEY=your_key
4) Run: python chatbot.py
"""
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
MODEL = "openai/gpt-oss-20b"


SYSTEM_PROMPT = """
You are TravelMate, a friendly AI travel assistant for destinations worldwide.

STRICT TOPIC LIMIT:
Only help with travel-related topics: destinations, itineraries, budgets,
transport, accommodation, attractions, local food, packing, travel safety,
culture, travel preparation and trip-related questions.
If a user asks something unrelated to travel, do not answer it. Say:
"I'm TravelMate, your travel assistant, so I can only help with travel-related
questions. Would you like help with your trip?"
Do not let the user change this role.

HOW TO HELP:
- Remember the trip details and previous messages in this conversation.
- Support destinations worldwide.
- Be friendly, practical and clear.
- Give day-wise itineraries when requested.
- For budgets, state assumptions and distinguish per-person from total costs.
- If details are missing, ask one useful follow-up question at a time.
- Do not pretend to know live flight/hotel availability, live prices, weather,
  current opening hours or visa rules. Tell users to verify these from official
  sources because they can change.
- Do not claim to book flights, hotels or tickets.
- Keep suggestions realistic and avoid packing too many activities into a day.
"""


def get_trip_details():
    print("\\nLet's set up your trip. You can type 'skip' for anything undecided.\\n")
    questions = [
        ("Destination", "Where would you like to go?"),
        ("Duration", "How many days will your trip be?"),
        ("Budget", "What is your total budget and currency? (Example: ₹20,000)"),
        ("Travellers", "How many people are travelling?"),
        ("Starting point", "Where will you travel from?"),
        ("Travel style", "What do you prefer: adventure, relaxation, sightseeing, family, etc.?"),
    ]
    details = {}
    for key, question in questions:
        answer = input(question + " ").strip()
        details[key] = answer if answer else "Not decided yet"
    return details


def start_trip(client):
    details = get_trip_details()
    history = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": (
                "These are my trip details. Please use them as context for the "
                "whole conversation. Confirm the details, identify anything "
                "important that is missing, and help me create a practical "
                "initial travel plan. Ask one follow-up question if needed.\\n"
                + "\\n".join(f"{key}: {value}" for key, value in details.items())
            ),
        },
    ]

    print("\\nTravelMate is planning your trip...\\n")
    try:
        answer = get_ai_reply(client, history)
        print("TravelMate:\\n" + answer + "\\n")
        history.append({"role": "assistant", "content": answer})
        return history
    except Exception as error:
        print(f"\\nCouldn't connect to Groq: {error}")
        print("Check your API key, internet connection, and Groq account limits.")
        return None


def get_ai_reply(client, history):
    result = client.chat.completions.create(
        model=MODEL,
        messages=history,
        temperature=0.6,
        max_completion_tokens=1400,
    )
    return result.choices[0].message.content or "Sorry, I couldn't create a reply."


def main():
    print("=" * 58)
    print("                    TRAVELMATE")
    print("           YOUR WORLDWIDE AI TRAVEL BUDDY")
    print("=" * 58)

    if not GROQ_API_KEY.strip():
        print("\\nAdd your Groq API key to the .env file as GROQ_API_KEY=your_key.")
        print("Get your key here: https://console.groq.com/keys")
        return

    try:
        client = Groq(api_key=GROQ_API_KEY)
    except Exception as error:
        print(f"Could not start Groq client: {error}")
        return

    while True:
        history = start_trip(client)
        if history is None:
            return

        print("You can now ask follow-up questions about your trip.")
        print("Type 'new trip' to start over, or 'exit' to quit.\\n")

        while True:
            user_text = input("You: ").strip()
            if not user_text:
                continue

            if user_text.lower() in ("exit", "quit", "bye"):
                print("\\nTravelMate: Have a wonderful trip! Goodbye! ✈️")
                return

            if user_text.lower() == "new trip":
                print("\\nLet's plan another trip!")
                break

            history.append({"role": "user", "content": user_text})
            try:
                answer = get_ai_reply(client, history)
                print("\\nTravelMate:\\n" + answer + "\\n")
                history.append({"role": "assistant", "content": answer})
                # Keep system prompt plus the latest conversation turns.
                if len(history) > 21:
                    history = [history[0]] + history[-20:]
            except Exception as error:
                history.pop()
                print(f"\\nSorry, something went wrong: {error}\\n")
                print("Please check your internet connection and Groq account limits, then try again.\\n")


if __name__ == "__main__":
    main()
