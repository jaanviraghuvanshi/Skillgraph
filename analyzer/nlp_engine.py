
import re

# Canonical skill names and their alternative names
SKILL_ALIASES = {
    "Python": ["python", "py"],
    "C++": ["c++"],
    "C": ["c language", "c programming"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "HTML": ["html"],
    "CSS": ["css"],
    "SQL": ["sql", "structured query language"],
    "Django": ["django"],
    "FastAPI": ["fastapi"],
    "Flask": ["flask"],
    "React": ["react", "reactjs"],
    "Node.js": ["node.js", "nodejs"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Matplotlib": ["matplotlib"],
    "Statistics": ["statistics", "statistical analysis"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning", "dl"],
    "NLP": ["natural language processing", "nlp"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "Data Analysis": ["data analysis", "data analytics"],
    "Data Visualization": ["data visualization"],
    "Git": ["git", "github"],
    "REST API": ["rest api", "restful api"],
    "MongoDB": ["mongodb"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MySQL": ["mysql"],
    "OOP": ["object oriented programming", "oop"],
    "Data Structures": ["data structures", "dsa"],
    "Algorithms": ["algorithms"],
    "Docker": ["docker"],
    "Linux": ["linux"],
    "Excel": ["excel", "microsoft excel"],
    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
}

SKILL_CATEGORIES = {
    "Python": "Programming",
    "C++": "Programming",
    "C": "Programming",
    "Java": "Programming",
    "JavaScript": "Programming",
    "HTML": "Web Development",
    "CSS": "Web Development",
    "SQL": "Database",
    "Django": "Web Development",
    "FastAPI": "Web Development",
    "Flask": "Web Development",
    "React": "Web Development",
    "Node.js": "Web Development",
    "Pandas": "Data Science",
    "NumPy": "Data Science",
    "Matplotlib": "Data Science",
    "Statistics": "Mathematics",
    "Machine Learning": "Artificial Intelligence",
    "Deep Learning": "Artificial Intelligence",
    "NLP": "Artificial Intelligence",
    "TensorFlow": "Artificial Intelligence",
    "PyTorch": "Artificial Intelligence",
    "Scikit-learn": "Artificial Intelligence",
    "Data Analysis": "Data Science",
    "Data Visualization": "Data Science",
    "Git": "Tools",
    "REST API": "Web Development",
    "MongoDB": "Database",
    "PostgreSQL": "Database",
    "MySQL": "Database",
    "OOP": "Programming",
    "Data Structures": "Computer Science",
    "Algorithms": "Computer Science",
    "Docker": "Tools",
    "Linux": "Tools",
    "Excel": "Data Analysis",
    "Power BI": "Data Analysis",
    "Tableau": "Data Analysis",
}


def extract_skills(text):
    """Find recognised skills in the user's text."""
    text = text.lower()
    found = []

    # Check longer phrases first to avoid partial matches
    all_aliases = sorted(
        SKILL_ALIASES.items(),
        key=lambda item: max(len(alias) for alias in item[1]),
        reverse=True
    )

    for skill, aliases in all_aliases:
        for alias in aliases:
            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, text):
                found.append(skill)
                break

    return found


def categorize_skills(skills):
    """Group recognised skills by their category."""
    categories = {}

    for skill in skills:
        category = SKILL_CATEGORIES.get(skill, "Other")
        categories.setdefault(category, []).append(skill)

    return categories
