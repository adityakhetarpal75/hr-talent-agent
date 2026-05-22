from langgraph.graph import StateGraph, END
from typing import TypedDict
from agents.screening_agent import screening_agent
from agents.scheduler_agent import scheduler_agent
from agents.email_agent import email_agent

class HRState(TypedDict):
    resume_text: str
    job_description: str
    candidate_name: str
    candidate_email: str
    screening_result: str
    interview_time: str
    meet_link: str
    email_draft: str
    decision: str

def run_screening(state: HRState) -> HRState:
    print("Running Screening Agent...")
    result = screening_agent(state["resume_text"], state["job_description"])
    state["screening_result"] = result
    if "STRONG YES" in result or "YES" in result:
        state["decision"] = "PROCEED"
    else:
        state["decision"] = "REJECT"
    return state

def run_scheduler(state: HRState) -> HRState:
    print("Running Scheduler Agent...")
    result = scheduler_agent(
        state["candidate_name"],
        state["candidate_email"]
    )
    state["interview_time"] = result["interview_time"]
    state["meet_link"] = result["meet_link"]
    return state

def run_email(state: HRState) -> HRState:
    print("Running Email Agent...")
    result = email_agent(
        state["candidate_name"],
        state["candidate_email"],
        state["interview_time"],
        state["meet_link"],
        state["screening_result"]
    )
    state["email_draft"] = result
    return state

def reject_candidate(state: HRState) -> HRState:
    print("Candidate rejected.")
    state["email_draft"] = f"Thank you for applying, {state['candidate_name']}. We will not be moving forward at this time."
    return state

def route_decision(state: HRState) -> str:
    if state["decision"] == "PROCEED":
        return "scheduler"
    return "reject"

def build_graph():
    graph = StateGraph(HRState)
    graph.add_node("screening", run_screening)
    graph.add_node("scheduler", run_scheduler)
    graph.add_node("email", run_email)
    graph.add_node("reject", reject_candidate)
    graph.set_entry_point("screening")
    graph.add_conditional_edges("screening", route_decision, {
        "scheduler": "scheduler",
        "reject": "reject"
    })
    graph.add_edge("scheduler", "email")
    graph.add_edge("email", END)
    graph.add_edge("reject", END)
    return graph.compile()