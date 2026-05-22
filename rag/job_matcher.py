from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document

embeddings = OllamaEmbeddings(model="codellama")

def build_knowledge_base():
    docs = [
        Document(page_content="""
            Strong Python Engineer Profile:
            - 5 years Python experience
            - FastAPI and Django expert
            - AWS certified, used S3, Lambda, EC2
            - PostgreSQL and Redis experience
            - Led team of 3 engineers
            - Docker and Kubernetes proficient
            OUTCOME: HIRED
        """),
        Document(page_content="""
            Mid Level Python Developer:
            - 3 years Python experience
            - FastAPI REST APIs
            - Basic AWS knowledge
            - PostgreSQL experience
            - No leadership experience
            OUTCOME: HIRED
        """),
        Document(page_content="""
            Weak Candidate Profile:
            - 1 year Python experience
            - Only academic projects
            - No cloud experience
            - No database experience
            - No production systems
            OUTCOME: REJECTED
        """),
        Document(page_content="""
            Senior ML Engineer Profile:
            - 6 years Python experience
            - TensorFlow, PyTorch, scikit-learn
            - AWS SageMaker experience
            - Built production ML pipelines
            - Published research papers
            OUTCOME: HIRED
        """),
        Document(page_content="""
            Career Changer Profile:
            - 2 years Python experience
            - Bootcamp graduate
            - No professional API experience
            - Basic SQL only
            - No cloud experience
            OUTCOME: REJECTED
        """),
    ]

    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local("rag/knowledge_base")
    print("Knowledge base built successfully")
    return vectorstore

def load_knowledge_base():
    try:
        vectorstore = FAISS.load_local(
            "rag/knowledge_base",
            embeddings,
            allow_dangerous_deserialization=True
        )
        return vectorstore
    except:
        return build_knowledge_base()

def retrieve_similar_profiles(resume_text: str, k: int = 2) -> str:
    vectorstore = load_knowledge_base()
    results = vectorstore.similarity_search(resume_text, k=k)
    context = ""
    for i, doc in enumerate(results):
        context += f"Similar Profile {i+1}:\n{doc.page_content}\n\n"
    return context