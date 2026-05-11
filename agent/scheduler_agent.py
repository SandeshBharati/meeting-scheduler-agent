from pydantic_ai import Agent
from db.storage import get_session
from core.scheduler import create_meeting, get_all_meetings
from datetime import datetime


def register_scheduler_tools(agent: Agent):

    @agent.tool_plain
    def schedule_meeting(title: str, start_time: str, end_time: str, description: str = "") -> dict:
        """Schedule a meeting with title, start_time, end_time (ISO format), and an optional description."""

        start = datetime.fromisoformat(start_time)
        end = datetime.fromisoformat(end_time)

        if end <= start:
            return {"error": "End time must be after start time"}

        with get_session() as session:
            return create_meeting(session, title, start, end, description)

    @agent.tool_plain
    def list_meetings() -> list:
        """List all scheduled meetings."""
        with get_session() as session:
            return get_all_meetings(session)