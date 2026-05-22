from agents.scheduler_agent import scheduler_agent

result = scheduler_agent(
    candidate_name="John Smith",
    candidate_email="adityakhetarpal7@gmail.com"
)

print("Event created!")
print(f"Interview Time: {result['interview_time']}")
print(f"Event ID: {result['event_id']}")
print(f"Meet Link: {result['meet_link']}")