
CAREER_REQUIREMENTS = {
    "Data Analyst": [
        "Python", "SQL", "Excel", "Pandas",
        "Statistics", "Data Analysis", "Data Visualization",
        "Power BI", "Tableau"
    ],

    "Data Scientist": [
        "Python", "SQL", "Pandas", "NumPy",
        "Statistics", "Machine Learning", "Scikit-learn",
        "Data Visualization", "Matplotlib", "Deep Learning"
    ],

    "ML Engineer": [
        "Python", "Machine Learning", "Deep Learning",
        "Scikit-learn", "TensorFlow", "PyTorch",
        "NumPy", "Pandas", "Git", "Docker"
    ],

    "Backend Developer": [
        "Python", "Django", "FastAPI", "Flask",
        "SQL", "PostgreSQL", "REST API",
        "Git", "Docker", "Linux"
    ],

    "Full Stack Developer": [
        "HTML", "CSS", "JavaScript", "React",
        "Node.js", "SQL", "MongoDB",
        "REST API", "Git", "Python"
    ],
}


def calculate_career_readiness(user_skills, career):
    """Compare user skills with the selected career requirements."""

    required_skills = CAREER_REQUIREMENTS.get(career, [])

    user_skill_set = set(user_skills)
    required_skill_set = set(required_skills)

    matched_skills = sorted(user_skill_set & required_skill_set)
    missing_skills = sorted(required_skill_set - user_skill_set)

    total_required = len(required_skills)

    if total_required:
        score = round((len(matched_skills) / total_required) * 100)
    else:
        score = 0

    return {
        "career": career,
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "total_required": total_required,
    }
