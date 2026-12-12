# 🌍 TravelMate – AI Travel Planner Chatbot

TravelMate is an AI-powered travel planning chatbot that helps users plan trips and get personalized travel suggestions through a simple conversational interface.

Built using Python and the Groq API, TravelMate acts as a virtual travel buddy, helping users explore destinations and make travel plans based on their preferences.

## ✨ Features

- 🌎 Supports travel planning for destinations worldwide.
- 📅 Collects trip duration and travel details.
- 💰 Considers the user's travel budget and currency.
- 👥 Supports individual and group travel planning.
- 📍 Collects the starting location.
- 🏕️ Understands travel preferences such as adventure and relaxation.
- 🤖 Provides AI-generated travel suggestions and answers travel-related questions.
- 🔒 Restricts conversations to travel-related topics.

## 🛠️ Technologies Used

- **Python** – Backend development
- **Groq API** – AI-powered responses
- **Python-dotenv** – Secure API key management

## 📁 Project Structure

```text
Travelmate/
│
├── TravelMate_Groq/
│   └── chatbot.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/janani2006123-dotcom/Travelmate.git
```

### 2. Navigate to the project folder

```bash
cd Travelmate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root folder and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from [Groq Console](https://console.groq.com/keys).

### 5. Run the chatbot

```bash
cd TravelMate_Groq
python chatbot.py
```

## 💬 Example Usage

TravelMate collects the following information through a conversation:

- Destination: Malaysia
- Duration: 8 days
- Budget: ₹2,00,000
- Travellers: 2
- Starting Location: Bangalore
- Travel Style: Adventure

Based on these details, the chatbot provides relevant travel suggestions and answers follow-up travel questions.

## 🔐 Security

- API keys are stored in a local `.env` file.
- The `.env` file is excluded from Git using `.gitignore`.
- Never upload your actual API key to GitHub.

## 🎓 Project Information

**Project Name:** TravelMate – AI Travel Planner Chatbot

**Project Type:** Academic Mini Project

**Domain:** Artificial Intelligence / Chatbots

**Developed Using:** Python and Groq API

---

*TravelMate – Your Worldwide AI Travel Buddy! 🌍✈️*