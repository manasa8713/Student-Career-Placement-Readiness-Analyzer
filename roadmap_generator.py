from typing import Dict, List
from langchain_core.output_parsers import StrOutputParser
from models.llm_config import load_chat_model
from prompts.roadmap_prompt import roadmap_prompt
from prompts.interview_prompt import interview_prompt
from services.profile_analyzer import extract_clean_text


def generate_roadmap(data: Dict, missing_skills: List[str], role: str) -> str:
    llm = load_chat_model()
    chain = roadmap_prompt | llm | StrOutputParser()
    raw = chain.invoke(
        {
            "student_name": data.get("student_name", "Student"),
            "career_role": role,
            "missing_skills": ", ".join(missing_skills) if missing_skills else "Advanced specialization",
            "projects": (data.get("projects") or "").strip() or "Not provided",
            "technical_skills": ", ".join(data.get("technical_skills") or []) or "Not provided",
        }
    )
    return extract_clean_text(raw)


def generate_interview_guide(data: Dict, role: str, missing_skills: List[str]) -> str:
    llm = load_chat_model()
    chain = interview_prompt | llm | StrOutputParser()
    raw = chain.invoke(
        {
            "student_name": data.get("student_name", "Student"),
            "career_role": role,
            "programming_skills": ", ".join(data.get("programming_skills") or []) or "Not provided",
            "technical_skills": ", ".join(data.get("technical_skills") or []) or "Not provided",
            "projects": (data.get("projects") or "").strip() or "Not provided",
            "missing_skills": ", ".join(missing_skills) if missing_skills else "System design & optimization",
        }
    )
    return extract_clean_text(raw)
