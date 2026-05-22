from langchain_ollama import OllamaLLM
from rag.job_matcher import retrieve_similar_profiles

llm = OllamaLLM(model="codellama")

def screening_agent(resume_text: str, job_description: str) -> str:
    
    # FAISS RETRIEVAL WITH LOGS
    print("\n" + "="*50)
    print("🔍 RAG: Querying FAISS knowledge base...")
    
    similar_profiles = retrieve_similar_profiles(resume_text)
    
    if similar_profiles and similar_profiles.strip():
        print("✅ RAG: Knowledge base returned results")
        print("📚 RAG: Similar profiles retrieved:")
        print("-"*40)
        print(similar_profiles[:500])  # print first 500 chars
        print("-"*40)
    else:
        print("⚠️  RAG: No similar profiles found in knowledge base")
    
    print("="*50 + "\n")
    
    prompt = f"""
    You are a senior HR recruiter screening candidates.
    
    SIMILAR PAST CANDIDATES FOR REFERENCE:
    {similar_profiles}
    
    JOB DESCRIPTION:
    {job_description}
    
    RESUME:
    {resume_text}
    
    Respond with exactly this format:
    
    CANDIDATE NAME: (extract from resume)
    
    MATCH SCORE: (0-100)
    
    STRENGTHS:
    - List top 3 matching skills
    
    GAPS:
    - List top 3 missing skills
    
    RECOMMENDATION: STRONG YES / YES / NO
    
    REASON: One sentence explanation
    """
    
    print("🤖 CodeLlama: Generating screening result...")
    result = llm.invoke(prompt)
    print("✅ CodeLlama: Done\n")
    
    return result