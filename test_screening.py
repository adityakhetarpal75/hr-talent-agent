from agents.screening_agent import screening_agent
from rag.job_matcher import retrieve_similar_profiles

resume = open("test_resume.txt").read()

job_description = """
Senior Python Engineer
Requirements:
- 3+ years Python experience
- FastAPI or Django
- AWS or cloud experience
- PostgreSQL or MySQL
- REST API design
- Nice to have: Docker, Kubernetes
"""

print("=== RETRIEVED PROFILES ===")
profiles = retrieve_similar_profiles(resume)
print(profiles)

print("=== SCREENING RESULT ===")
result = screening_agent(resume, job_description)
print(result)