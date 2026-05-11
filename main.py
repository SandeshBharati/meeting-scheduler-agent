from db.storage import Base, engine
import db.models  # noqa: F401 — registers Meeting model with Base metadata
from agent.build_agent import build_agent

Base.metadata.create_all(engine)

agent = build_agent()

message_history = []

while True:
    user = input("You: ")

    if user.lower() in ["exit", "quit"]:
        break

    result = agent.run_sync(user, message_history=message_history)
    message_history = result.all_messages()
    print("Agent:", result.output)