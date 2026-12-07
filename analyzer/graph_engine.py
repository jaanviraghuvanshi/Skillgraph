
import networkx as nx

from .career_engine import CAREER_REQUIREMENTS


# Relationships represent recommended learning prerequisites.
SKILL_DEPENDENCIES = {
    "Data Analyst": [
        ("Python", "Pandas"),
        ("SQL", "Data Analysis"),
        ("Excel", "Data Analysis"),
        ("Pandas", "Data Analysis"),
        ("Statistics", "Data Analysis"),
        ("Data Analysis", "Data Visualization"),
        ("Data Visualization", "Power BI"),
        ("Data Visualization", "Tableau"),
    ],

    "Data Scientist": [
        ("Python", "Pandas"),
        ("Python", "NumPy"),
        ("Statistics", "Machine Learning"),
        ("Pandas", "Data Analysis"),
        ("NumPy", "Machine Learning"),
        ("Machine Learning", "Scikit-learn"),
        ("Machine Learning", "Deep Learning"),
        ("Matplotlib", "Data Visualization"),
    ],

    "ML Engineer": [
        ("Python", "NumPy"),
        ("Python", "Pandas"),
        ("NumPy", "Machine Learning"),
        ("Pandas", "Machine Learning"),
        ("Machine Learning", "Scikit-learn"),
        ("Machine Learning", "Deep Learning"),
        ("Deep Learning", "TensorFlow"),
        ("Deep Learning", "PyTorch"),
        ("Git", "Docker"),
    ],

    "Backend Developer": [
        ("Python", "Django"),
        ("Python", "FastAPI"),
        ("Python", "Flask"),
        ("SQL", "PostgreSQL"),
        ("Django", "REST API"),
        ("FastAPI", "REST API"),
        ("Flask", "REST API"),
        ("REST API", "Docker"),
        ("Linux", "Docker"),
    ],

    "Full Stack Developer": [
        ("HTML", "CSS"),
        ("CSS", "JavaScript"),
        ("JavaScript", "React"),
        ("JavaScript", "Node.js"),
        ("SQL", "MongoDB"),
        ("Node.js", "REST API"),
        ("React", "REST API"),
        ("Git", "Docker"),
    ],
}


def build_skill_graph(career, user_skills):
    """Build a career-specific skill dependency graph."""

    required_skills = CAREER_REQUIREMENTS.get(career, [])

    graph = nx.DiGraph()

    # Include every skill required by the selected career.
    graph.add_nodes_from(required_skills)

    # Add only relationships between skills in this career profile.
    for prerequisite, dependent in SKILL_DEPENDENCIES.get(career, []):
        if prerequisite in required_skills and dependent in required_skills:
            graph.add_edge(prerequisite, dependent)

    user_skill_set = set(user_skills)

    nodes = []

    for skill in graph.nodes():
        is_known = skill in user_skill_set

        nodes.append({
            "id": skill,
            "label": skill,
            "status": "Already know" if is_known else "To learn",
            "color": {
                "background": "#237a57" if is_known else "#6741a5",
                "border": "#64d9a1" if is_known else "#b79aff",
            },
        })

    edges = []

    for source, target in graph.edges():
        edges.append({
            "from": source,
            "to": target,
            "arrows": "to",
        })

    return {
        "nodes": nodes,
        "edges": edges,
    }
