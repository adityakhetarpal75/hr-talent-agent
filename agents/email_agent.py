from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="codellama")

def email_agent(
    candidate_name: str,
    candidate_email: str,
    interview_time: str,
    meet_link: str,
    screening_result: str
) -> str:
    prompt = f"""
    You are an HR coordinator writing a professional interview invitation email.
    
    Candidate: {candidate_name}
    Email: {candidate_email}
    Interview Time: {interview_time}
    Meet Link: {meet_link}
    Screening Notes: {screening_result}
    
    Write a professional, warm interview invitation email.
    
    Include:
    - Congratulations on being selected
    - Interview date and time
    - Google Meet link
    - What to expect (45 min technical interview)
    - Ask them to confirm attendance
    
    Format:
    SUBJECT: ...
    
    BODY:
    ...
    """
    return llm.invoke(prompt)