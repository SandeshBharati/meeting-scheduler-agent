from sqlalchemy import Column, Integer, String, DateTime
from .storage import Base


class Meeting(Base):
    __tablename__ = "meetings"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(String, default="")
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "start_time": str(self.start_time),
            "description": self.description,
            "end_time": str(self.end_time),
            
        }