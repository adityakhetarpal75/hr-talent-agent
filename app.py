import streamlit as st
from graph.workflow import build_graph

st.set_page_config(
    page_title="HR Talent Agent",
    page_icon="👥",
    layout="wide"
)

st.title("👥 HR Talent Acquisition Agent")
st.caption("Powered by LangGraph + Google Calendar — Screen · Schedule · Email")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Resume")
    resume_input = st.text_area(
        "Paste resume here",
        height=300,
        placeholder="Paste candidate resume text here..."
    )

with col2:
    st.subheader("💼 Job Description")
    jd_input = st.text_area(
        "Paste job description here",
        height=300,
        placeholder="Paste job description here..."
    )

st.subheader("👤 Candidate Details")
c1, c2 = st.columns(2)
with c1:
    candidate_name = st.text_input("Candidate Name", placeholder="John Smith")
with c2:
    candidate_email = st.text_input("Candidate Email", placeholder="john@email.com")

if st.button("🚀 Run HR Agent", type="primary"):
    if not all([resume_input, jd_input, candidate_name, candidate_email]):
        st.warning("Please fill in all fields.")
    else:
        with st.spinner("Running HR agents... this takes 1-2 minutes"):
            graph = build_graph()
            result = graph.invoke({
                "resume_text": resume_input,
                "job_description": jd_input,
                "candidate_name": candidate_name,
                "candidate_email": candidate_email,
                "screening_result": "",
                "interview_time": "",
                "meet_link": "",
                "email_draft": "",
                "decision": ""
            })

        decision = result["decision"]

        if decision == "PROCEED":
            st.success("✅ Candidate Selected — Interview Scheduled!")
        else:
            st.error("❌ Candidate Not Selected")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📊 Screening Result")
            st.text_area("screening", result["screening_result"], height=300, label_visibility="collapsed")

        with col2:
            st.subheader("📧 Email Draft")
            st.text_area("email", result["email_draft"], height=300, label_visibility="collapsed")

        if decision == "PROCEED":
            st.subheader("📅 Interview Details")
            st.info(f"**Time:** {result['interview_time']}")
            st.info(f"**Meet Link:** {result['meet_link']}")