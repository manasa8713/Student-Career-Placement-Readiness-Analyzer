from typing import List, Literal
from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser


class SkillGapItem(BaseModel):
    skill: str = Field(..., description="Skill name evaluated for the target role")
    current_evidence: str = Field(..., description="Current evidence from profile, projects, or certifications")
    role_importance: Literal["High", "Medium", "Low"] = Field(..., description="Importance for target role")
    recommendation: str = Field(..., description="Actionable step to close the gap")


class RoleRecommendationItem(BaseModel):
    job_title: str = Field(..., description="Recommended job role")
    reason: str = Field(..., description="Why this role fits the student's profile")
    relevant_existing_skills: List[str] = Field(default_factory=list)
    missing_skills: List[str] = Field(default_factory=list)
    suggested_preparation: List[str] = Field(default_factory=list)


class RoadmapWeekItem(BaseModel):
    week: str = Field(..., description="Week label, e.g., Week 1")
    topic: str = Field(..., description="Skill or topic to focus on")
    why_important: str = Field(..., description="Why it matters for the target role")
    activity: str = Field(..., description="Practical learning activity or mini-project")
    expected_outcome: str = Field(..., description="Expected deliverable or capability")
    priority: Literal["High", "Medium", "Low"] = Field(..., description="Priority level")
    duration: str = Field(..., description="Estimated time commitment, e.g., 8-10 hours")


class InterviewQuestionItem(BaseModel):
    category: Literal["Technical", "Coding", "Project", "HR"] = Field(...)
    question: str = Field(...)
    focus_area: str = Field(...)


class CareerAnalysisReport(BaseModel):
    student_summary: str = Field(..., min_length=20, description="Structured summary of student profile")
    target_role: str = Field(..., min_length=2, description="Selected target job role")
    strengths: List[str] = Field(..., min_length=1, description="Evidence-backed strengths")
    skill_gaps: List[SkillGapItem] = Field(default_factory=list)
    recommended_roles: List[RoleRecommendationItem] = Field(..., min_length=1)
    readiness_score: float = Field(..., ge=0.0, le=100.0, description="Readiness score between 0 and 100")
    score_explanation: str = Field(..., min_length=10, description="Explanation of readiness score and caveats")
    learning_roadmap: List[RoadmapWeekItem] = Field(..., min_length=1)
    interview_questions: List[InterviewQuestionItem] = Field(..., min_length=1)
    revision_topics: List[str] = Field(default_factory=list)
    limitations: List[str] = Field(default_factory=list, description="Missing evidence or evaluation limits")


career_analysis_parser = PydanticOutputParser(pydantic_object=CareerAnalysisReport)
