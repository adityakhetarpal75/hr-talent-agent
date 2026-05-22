from agents.email_agent import email_agent

result = email_agent(
    candidate_name="John Smith",
    candidate_email="john.smith@email.com",
    interview_time="April 21, 2026 at 10:00 AM",
    meet_link="https://meet.google.com/yxn-qaak-hyi",
    screening_result="MATCH SCORE: 80. RECOMMENDATION: STRONG YES"
)

print(result)