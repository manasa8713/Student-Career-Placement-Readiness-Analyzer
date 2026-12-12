import sys
from pathlib import Path
import pandas as pd
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from config.settings import CAREER_DOMAINS, PROGRAMMING_OPTIONS, TECHNICAL_OPTIONS
from models.llm_config import ModelConfigurationError
from utils.validators import validate_student_profile
from services.profile_analyzer import generate_profile_summary, generate_strength_analysis
from services.career_analyzer import (
    analyze_technical_skills,
    calculate_readiness,
    extract_missing_skills,
    generate_skill_gaps,
    generate_structured_career_report,
    recommend_job_roles,
)
from services.roadmap_generator import generate_interview_guide, generate_roadmap

st.set_page_config(
    page_title="Student Career & Placement Readiness Analyzer",
    page_icon="🎓",
    layout="wide",
)

# Session state initialization
for key, default in {
    "student_data": None,
    "skill_results": None,
    "gap_results": None,
    "recommendations": None,
    "profile_summary": None,
    "strength_analysis": None,
    "structured_report": None,
    "roadmap_text": None,
    "interview_text": None,
}.items():
    if key not in st.session_state:
        st.session_state[key] = default


def assessment_input(category: str):
    st.markdown(f"**{category}**")
    rating = st.selectbox(
        f"{category} rating (1 = Beginner, 5 = Advanced)",
        options=["Not assessed", 1, 2, 3, 4, 5],
        key=f"rating_{category}",
    )
    evidence = st.text_area(
        f"Supporting evidence for {category}",
        placeholder="Describe projects, coursework, scores, or portfolio links...",
        key=f"evidence_{category}",
    )
    return {
        "rating": None if rating == "Not assessed" else int(rating),
        "evidence": evidence,
    }


st.title("🎓 Student Career & Placement Readiness Analyzer")
st.caption("Advisory self-assessment powered by LangChain & Gemini — not a hiring guarantee.")

page = st.sidebar.radio(
    "Navigation",
    [
        "1. Home",
        "2. Student Profile Form",
        "3. Analysis Dashboard",
        "4. Learning Roadmap",
        "5. Interview Preparation",
    ],
)

selected_domain = st.sidebar.selectbox(
    "Target Career Domain",
    CAREER_DOMAINS,
    key="selected_domain",
)

if page == "1. Home":
    st.header("Welcome")
    st.write(
        "Evaluate your technical skills, project evidence, skill gaps, target roles, "
        "placement readiness score, learning roadmap, and interview prep."
    )
    c1, c2, c3 = st.columns(3)
    c1.info("**Structured Evaluation**\nCompares skills against role expectations and evidence.")
    c2.info("**Readiness Scoring**\nWeighted rubric with explicit handling of missing evidence.")
    c3.info("**Actionable Plan**\n8-week roadmap and tailored interview questions.")

elif page == "2. Student Profile Form":
    st.header("Student Profile & Self-Assessment")
    with st.form("student_information_form"):
        st.subheader("Personal & Academic Details")
        col1, col2 = st.columns(2)
        with col1:
            student_name = st.text_input("Student Name *")
            email = st.text_input("Email (Optional)")
            qualification = st.selectbox(
                "Qualification",
                ["B.Tech", "B.E.", "B.Sc", "BCA", "M.Tech", "MCA", "M.Sc", "MBA", "Other"],
            )
            branch = st.selectbox(
                "Branch",
                ["CSE", "ECE", "IT", "Data Science", "AI & ML", "EEE", "Mechanical", "Other"],
            )
        with col2:
            graduation_year = st.number_input("Graduation Year", min_value=2000, max_value=2035, value=2026)
            score_type = st.radio("Academic Score Type", ["Percentage", "CGPA"], horizontal=True)
            if score_type == "Percentage":
                cgpa_scale = None
                academic_score = st.number_input("Academic Score (%)", min_value=0.0, max_value=100.0, value=75.0)
            else:
                cgpa_scale = st.selectbox("CGPA Scale", [4.0, 5.0, 10.0], index=2)
                academic_score = st.number_input(
                    f"Academic Score (out of {cgpa_scale})",
                    min_value=0.0,
                    max_value=float(cgpa_scale),
                    value=float(cgpa_scale * 0.75),
                )

        st.subheader("Technical Skills")
        programming_skills = st.multiselect("Programming Skills", PROGRAMMING_OPTIONS)
        technical_skills = st.multiselect("Technical Skills", TECHNICAL_OPTIONS)

        st.subheader("Projects, Internships & Certifications")
        projects = st.text_area("Projects (include tools used and your role)")
        internship = st.text_area("Internship Experience")
        certifications = st.text_area("Certifications")

        st.subheader("Career Preferences")
        career_interest = st.selectbox("Career Interest", CAREER_DOMAINS)
        preferred_role = st.selectbox("Preferred Job Role", CAREER_DOMAINS + ["Other"])

        st.subheader("Placement Readiness Self-Assessment")
        assessments = {
            cat: assessment_input(cat)
            for cat in [
                "Technical Skills",
                "Project Experience",
                "Problem Solving",
                "Communication and Interview Preparation",
                "Resume and Portfolio Evidence",
            ]
        }

        submitted = st.form_submit_button("Save Profile & Run Analysis", use_container_width=True)

    if submitted:
        candidate = {
            "student_name": student_name,
            "email": email,
            "qualification": qualification,
            "branch": branch,
            "graduation_year": graduation_year,
            "score_type": score_type,
            "cgpa_scale": cgpa_scale,
            "academic_score": academic_score,
            "programming_skills": programming_skills,
            "technical_skills": technical_skills,
            "projects": projects,
            "internship": internship,
            "certifications": certifications,
            "career_interest": career_interest,
            "preferred_role": preferred_role,
            "assessments": assessments,
        }
        is_valid, errors = validate_student_profile(candidate)
        if not is_valid:
            for err in errors:
                st.error(err)
        else:
            st.session_state.student_data = candidate
            skill_res = analyze_technical_skills(candidate, selected_domain)
            gap_res = generate_skill_gaps(skill_res)
            rec_roles = recommend_job_roles(candidate)
            score, details, coverage = calculate_readiness(assessments)

            st.session_state.skill_results = skill_res
            st.session_state.gap_results = gap_res
            st.session_state.recommendations = rec_roles
            st.session_state.readiness = (score, details, coverage)

            try:
                with st.spinner("Generating AI summary, strengths, and structured report..."):
                    st.session_state.profile_summary = generate_profile_summary(candidate, selected_domain)
                    st.session_state.strength_analysis = generate_strength_analysis(candidate)
                    st.session_state.structured_report = generate_structured_career_report(
                        student_data=candidate,
                        selected_domain=selected_domain,
                        gap_results=gap_res,
                        recommendations=rec_roles,
                        readiness_score=score,
                        readiness_details=details,
                    )
                st.success("Profile saved and analysis completed! Open '3. Analysis Dashboard' in the sidebar.")
            except ModelConfigurationError as exc:
                st.error(f"Configuration Error: {exc}")
            except Exception as exc:
                st.error(f"Analysis failed: {exc}")

elif page == "3. Analysis Dashboard":
    st.header("Career & Readiness Analysis Dashboard")
    if st.session_state.student_data is None:
        st.info("Please submit the Student Profile Form first.")
    else:
        score, details, coverage = st.session_state.get("readiness", (None, [], 0))
        col_m1, col_m2 = st.columns(2)
        if score is not None:
            col_m1.metric("Readiness Score", f"{score} / 100")
            col_m2.metric("Evidence Coverage", f"{coverage}%")
            st.progress(min(max(score / 100.0, 0.0), 1.0))
        else:
            st.warning("Insufficient evidence to calculate a readiness score.")

        if details:
            st.subheader("Readiness Category Breakdown")
            st.dataframe(pd.DataFrame(details), use_container_width=True, hide_index=True)

        if st.session_state.profile_summary:
            st.subheader("Profile Summary")
            st.markdown(st.session_state.profile_summary)

        if st.session_state.strength_analysis:
            st.subheader("Evidence-Backed Strengths")
            st.markdown(st.session_state.strength_analysis)

        if st.session_state.skill_results:
            st.subheader("Technical Skill Evaluation")
            st.dataframe(pd.DataFrame(st.session_state.skill_results), use_container_width=True, hide_index=True)

        if st.session_state.gap_results:
            st.subheader("Skill Gap Analysis")
            st.dataframe(pd.DataFrame(st.session_state.gap_results), use_container_width=True, hide_index=True)

        if st.session_state.recommendations:
            st.subheader("Recommended Job Roles")
            st.dataframe(pd.DataFrame(st.session_state.recommendations), use_container_width=True, hide_index=True)

        if st.session_state.structured_report:
            report = st.session_state.structured_report
            with st.expander("View Validated Pydantic Schema Output & Limitations"):
                st.json(report.model_dump())
                if report.limitations:
                    st.write("**Limitations / Missing Evidence:**")
                    for lim in report.limitations:
                        st.write(f"- {lim}")

elif page == "4. Learning Roadmap":
    st.header("Personalized 8-Week Learning Roadmap")
    if st.session_state.student_data is None or st.session_state.skill_results is None:
        st.info("Please submit your profile and run analysis first.")
    else:
        missing = extract_missing_skills(st.session_state.skill_results)
        if st.button("Generate Learning Roadmap", use_container_width=True):
            try:
                with st.spinner("Building your learning roadmap..."):
                    st.session_state.roadmap_text = generate_roadmap(
                        st.session_state.student_data, missing, selected_domain
                    )
            except Exception as exc:
                st.error(f"Could not generate roadmap: {exc}")

        if st.session_state.roadmap_text:
            st.markdown(st.session_state.roadmap_text)

elif page == "5. Interview Preparation":
    st.header("Interview Preparation Guide")
    if st.session_state.student_data is None or st.session_state.skill_results is None:
        st.info("Please submit your profile and run analysis first.")
    else:
        missing = extract_missing_skills(st.session_state.skill_results)
        if st.button("Generate Interview Guide", use_container_width=True):
            try:
                with st.spinner("Preparing role and project interview questions..."):
                    st.session_state.interview_text = generate_interview_guide(
                        st.session_state.student_data, selected_domain, missing
                    )
            except Exception as exc:
                st.error(f"Could not generate interview guide: {exc}")

        if st.session_state.interview_text:
            st.markdown(st.session_state.interview_text)
