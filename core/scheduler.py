from db.models import Meeting


def is_conflict(session, start_time, end_time):
    meetings = session.query(Meeting).all()

    for m in meetings:
        if start_time < m.end_time and end_time > m.start_time:
            return True

    return False

#Create Meeting
def create_meeting(session, title, start_time, end_time, description=""):
    if is_conflict(session, start_time, end_time):
        return {
            "error": "Time conflict",
            "message": "Another meeting exists in this time range"
        }

    meeting = Meeting(
        title=title,
        description=description,
        start_time=start_time,
        end_time=end_time,
    )

    session.add(meeting)
    session.commit()
    session.refresh(meeting)

    return meeting.to_dict()

#Get All Meetings
def get_all_meetings(session):
    meetings = session.query(Meeting).all()
    return [m.to_dict() for m in meetings]
