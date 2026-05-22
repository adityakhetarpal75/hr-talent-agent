from graph.workflow import build_graph

resume = open("test_resume.txt").read()

job_description = """
Senior Python Engineer
Requirements:
- 3+ years Python experience
- FastAPI or Django
- AWS or cloud experience
- PostgreSQL or MySQL
- REST API design
"""

graph = build_graph()

result = graph.invoke({
    "resume_text": resume,
    "job_description": job_description,
    "candidate_name": "John Smith",
    "candidate_email": "adityakhetarpal7@gmail.com",
    "screening_result": "",
    "interview_time": "",
    "meet_link": "",
    "email_draft": "",
    "decision": ""
})

print("\n===== SCREENING RESULT =====")
print(result["screening_result"])
print("\n===== INTERVIEW SCHEDULED =====")
print(f"Time: {result['interview_time']}")
print(f"Meet: {result['meet_link']}")
print("\n===== EMAIL DRAFT =====")
print(result["email_draft"])