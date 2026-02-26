# Campus Micro-City Dashboard

This repository contains a Streamlit-based live dashboard that simulates a "Campus as Micro-City" environment. It showcases **KPIs**, **insights charts**, and an AI chatbot powered by a LangChain SQL agent (optional).

## Features

- **Header** with last-updated timestamp and manual refresh button
- **Six KPI cards** arranged in two rows
- **Three insight sections**: Mobility Pulse, Sustainability Watch, Space + Maintenance
- **Sidebar chatbot** (`Campus Advisor`) that can respond to queries about the SQLite database
- Auto-refresh every 15 seconds (configurable)

## Installation

```powershell
cd c:\Users\STUDENT\Desktop\AMD_Hackathon
python -m venv venv
venv\Scripts\activate
pip install -r requirement.txt
```

> The `requirement.txt` contains the packages needed for running the dashboard. If you plan to use the chatbot with Groq, set `GROQ_API_KEY` in your environment.

## Running

```powershell
python create_db.py    # creates campus.db with sample data
streamlit run app.py
```

The app will open in your browser. Every 15 seconds it auto-refreshes, and you can also press the **Refresh** button.

## Chatbot

The sidebar supports simple text queries. If `langchain` and `langchain-groq` are installed and you have a valid API key, the chatbot will attempt to use a Groq Llama-3.3-70B model to answer questions using the SQLite database. Otherwise it just echoes back your input as a stub.

### Example questions

- "Show footfall at Library gate yesterday"
- "Recommend shuttle changes for tomorrow"
- "Which bins will overflow in next 4 hours?"
- "Overall campus health score this week"

## Notes

- All data is randomly generated for demonstration purposes. You can replace `create_db.py` or modify the database as needed.
- The layout is a single page with scrollable sections and a fixed sidebar for the chatbot.
