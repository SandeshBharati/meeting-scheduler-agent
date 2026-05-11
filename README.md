# Meeting Scheduler Agent

An AI-powered meeting scheduling agent that uses natural language processing to help you schedule, manage, and view meetings with automatic conflict detection.

## Features

- **Natural Language Scheduling**: Schedule meetings using conversational AI
- **Conflict Detection**: Automatically prevents overlapping meetings
- **Meeting Management**: View all scheduled meetings
- **Persistent Storage**: Meetings are stored in PostgreSQL database
- **Interactive CLI**: User-friendly command-line interface

## Project Structure

```
Meeting Scheduler Agent/
├── main.py                 # Entry point - interactive CLI loop
├── agent/
│   ├── __init__.py
│   ├── build_agent.py      # Agent configuration and setup
│   └── scheduler_agent.py  # Scheduler tools and agent integration
├── core/
│   ├── __init__.py
│   └── scheduler.py        # Core scheduling logic and conflict detection
├── db/
│   ├── __init__.py
│   ├── models.py           # Database models
│   └── storage.py          # Database connection and session management
└── .env                    # Environment configuration
```

## Requirements

- Python 3.8+
- PostgreSQL database
- Groq API key

## Installation

1. **Clone or set up the project**
   ```bash
   cd "Meeting Scheduler Agent"
   ```

2. **Install dependencies**
   ```bash
   pip install pydantic-ai groq psycopg2-binary sqlalchemy pydantic python-dotenv
   ```

3. **Set up environment variables**
   
   Create or update `.env` file with:
   ```
   GROQ_API_KEY="your_groq_api_key_here"
   DATABASE_URL="postgresql+psycopg2://user:password@localhost:5432/database_name"
   ```

4. **Create the database**
   
   Ensure your PostgreSQL database exists and is accessible with the credentials in `.env`

## Usage

Run the agent:
```bash
python main.py
```

You'll enter an interactive loop where you can:
- Schedule meetings: "Schedule a meeting with John tomorrow at 2 PM for 1 hour"
- List meetings: "Show me all meetings"
- Exit: Type "exit" or "quit"

## How It Works

1. **User Input**: You provide natural language requests
2. **AI Processing**: The Groq-powered agent interprets your request
3. **Scheduling Tools**: The agent uses available tools to schedule or retrieve meetings
4. **Conflict Detection**: The system automatically checks for time conflicts
5. **Database Storage**: Meetings are persisted in PostgreSQL
6. **Response**: The agent provides feedback on the operation

## API Tools

The agent has access to two main tools:

- `schedule_meeting(title, start_time, end_time, description)`: Schedule a new meeting with conflict detection
- `list_meetings()`: Retrieve all scheduled meetings

## Notes

- All timestamps should be in ISO format (e.g., "2026-05-11T14:00:00")
- The system prevents overlapping meetings automatically
- Message history is maintained for context-aware conversations

## License

This project is provided as-is for meeting scheduling purposes.
