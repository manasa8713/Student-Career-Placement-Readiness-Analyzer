# 🎓 Student Career & Placement Readiness Analyzer

An interactive AI-powered placement advisory dashboard built with **Streamlit**, **LangChain (LCEL)**, **Pydantic**, and **Google Gemini (`gemini-3.5-flash-lite`)**. It transforms raw student academic details, technical skills, projects, internships, and career preferences into structured placement readiness scores, skill-gap evaluations, recommended job roles, personalized learning roadmaps, and tailored interview preparation guides.

---

## 📌 Overview & Problem Statement

Many students possess strong academic foundations and programming knowledge, yet struggle to objectively measure their placement readiness or prioritize what to learn next. Common challenges include:
- Understanding how existing skills map to real-world industry roles.
- Identifying critical technical or practical gaps (such as missing projects, internships, or domain tools).
- Converting vague career goals into a structured study plan and interview preparation strategy.

The **Student Career & Placement Readiness Analyzer** bridges this gap by combining deterministic readiness evaluation with schema-validated Generative AI analysis.

---

## 🎯 Objectives

1. **Standardize Student Profiling:** Capture academic background, programming/technical stack, projects, internships, certifications, and career preferences in a clean multi-step interface.
2. **Quantify Placement Readiness:** Evaluate student profiles across core placement dimensions while explicitly accounting for missing practical evidence.
3. **Identify Skill Gaps & Role Fit:** Compare current capabilities against target career domains (e.g., Data Science, Data Analysis, Software Engineering, AI/ML) to highlight missing skills and suggest aligned roles.
4. **Deliver Actionable Preparation:** Generate a structured, step-by-step learning roadmap and role-specific interview questions using reliable, clean output formatting.

---

## ✨ Key Features & Analysis Modules

- **1. Student Profile & Strength Analysis:** Summarizes educational background, technical stack, and career goals while highlighting core strengths and flagging missing practical evidence (projects, internships, certifications).
- **2. Placement Readiness Score:** Evaluates readiness across key pillars (technical skills, project experience, problem solving, interview readiness, and portfolio evidence) so students understand the breakdown behind their score.
- **3. Skill Gap & Role Alignment:** Maps existing skills against target domain requirements to pinpoint missing competencies and recommend well-matched job roles.
- **4. Personalized Learning Roadmap:** Translates identified skill gaps and target roles into a prioritized, week-by-week learning and project-building progression.
- **5. Tailored Interview Preparation:** Generates targeted technical and behavioral interview questions customized to the student's projects, tech stack, and skill gaps.

---

## 🏗️ Tech Stack & Architecture

- **Frontend UI:** [Streamlit](https://streamlit.io/) (multi-page interactive dashboard)
- **LLM Orchestration:** [LangChain](https://www.langchain.com/) using **LCEL** (`prompt | llm | StrOutputParser`)
- **Model:** Google Gemini (`gemini-3.5-flash-lite`) via `langchain-google-genai`
- **Data Validation & Parsing:** [Pydantic](https://docs.pydantic.dev/) schemas & custom clean text block extraction (`extract_clean_text`) for reliable rendering
- **Environment Management:** `python-dotenv`

### Modular Project Structure

```text
student_career_analyzer/
├── app.py                     # Main Streamlit application & multi-view navigation
├── config/
│   └── settings.py            # Application constants, domain mappings & configuration
├── models/
│   └── llm_config.py          # Gemini model initialization & API key management
├── parsers/
│   └── schemas.py             # Pydantic models for structured profile & analysis data
├── prompts/
│   ├── profile_prompt.py      # Prompt template for student profile summary
│   ├── skill_prompt.py        # Prompt template for strength & skill evaluation
│   ├── roadmap_prompt.py      # Prompt template for personalized learning roadmap
│   └── interview_prompt.py    # Prompt template for tailored interview prep
├── services/
│   ├── profile_analyzer.py    # LCEL chains & clean text extraction for profile/strengths
│   └── roadmap_generator.py   # LCEL chains for roadmap & interview guide generation
├── utils/
│   └── scoring.py             # Readiness scoring & skill gap calculation helpers
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation