import streamlit as st
import plotly.express as px

from pdf_reader import extract_text
from jd_reader import extract_jd
from skill_matcher import match_skills
from interview_generator import generate_questions
from suggestions import generate_suggestions
from pdf_report import create_report

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ---------------- TITLE ----------------
st.title("📄 AI Resume Analyzer")

# ---------------- SIDEBAR ----------------
st.sidebar.title("📋 Dashboard")
st.sidebar.success("Project Status")
st.sidebar.write("✅ Resume Upload")
st.sidebar.write("✅ JD Upload")
st.sidebar.write("✅ ATS Score")
st.sidebar.write("✅ Skill Matching")
st.sidebar.write("✅ Resume Suggestions")
st.sidebar.write("✅ Interview Questions")
st.sidebar.write("✅ Charts")
st.sidebar.write("✅ PDF Report")

st.write("Upload your Resume and Job Description to calculate the ATS Match Score.")

# ---------------- FILE UPLOAD ----------------
col1, col2 = st.columns(2)

with col1:
    resume_file = st.file_uploader(
        "📄 Upload Resume",
        type=["pdf"],
        key="resume"
    )

with col2:
    jd_file = st.file_uploader(
        "💼 Upload Job Description",
        type=["pdf"],
        key="jd"
    )

# ---------------- PROCESS ----------------
if resume_file is not None and jd_file is not None:

    # Read PDFs
    resume_text = extract_text(resume_file)
    jd_text = extract_jd(jd_file)

    # Analyze Resume
    matched, missing, score = match_skills(resume_text, jd_text)

    # Generate Questions
    questions = generate_questions(matched)

    # Generate Suggestions
    suggestions = generate_suggestions(missing)

    st.success("✅ Analysis Completed")

    # ---------------- DASHBOARD ----------------

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("🎯 ATS Score", f"{score}%")

    with c2:
        st.metric("✅ Matched Skills", len(matched))

    with c3:
        st.metric("❌ Missing Skills", len(missing))

    with c4:
        st.metric("🎤 Interview Questions", len(questions))

    st.progress(score / 100)

    # ---------------- PIE CHART ----------------

    st.header("📊 Skill Distribution")

    fig = px.pie(
        names=["Matched Skills", "Missing Skills"],
        values=[len(matched), len(missing)],
        hole=0.45,
        title="Resume vs Job Description"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ---------------- TWO COLUMN LAYOUT ----------------

    left, right = st.columns(2)

    with left:

        st.subheader("✅ Matched Skills")

        if matched:
            for skill in matched:
                st.success(skill)
        else:
            st.info("No matched skills.")

        st.subheader("💡 Resume Improvement Suggestions")

        if suggestions:
            for tip in suggestions:
                st.info(tip)
        else:
            st.success("Excellent Resume!")

    with right:

        st.subheader("❌ Missing Skills")

        if missing:
            for skill in missing:
                st.warning(skill)
        else:
            st.success("No Missing Skills")

        st.subheader("🎯 Interview Questions")

        if questions:
            for i, q in enumerate(questions, start=1):
                st.write(f"{i}. {q}")
        else:
            st.info("No Interview Questions Available")

    # ---------------- RESUME PREVIEW ----------------

    with st.expander("📄 Resume Text"):
        st.text(resume_text)

    with st.expander("💼 Job Description"):
        st.text(jd_text)

    # ---------------- PDF REPORT ----------------

    report_file = create_report(
        score,
        matched,
        missing,
        suggestions,
        questions
    )

    with open(report_file, "rb") as pdf:

        st.download_button(
            label="📥 Download ATS Report",
            data=pdf,
            file_name="ATS_Report.pdf",
            mime="application/pdf"
        )

# ---------------- FOOTER ----------------

st.markdown("---")
st.caption("Developed by Abhinav | AI Resume Analyzer | Python + Streamlit")