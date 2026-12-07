
import networkx as nx

from .career_engine import CAREER_REQUIREMENTS
from .graph_engine import SKILL_DEPENDENCIES


def generate_learning_roadmap(career, user_skills):
    """Generate an ordered learning roadmap for a selected career."""

    required_skills = CAREER_REQUIREMENTS.get(career, [])
    user_skill_set = set(user_skills)

    # Build the career's prerequisite graph.
    graph = nx.DiGraph()
    graph.add_nodes_from(required_skills)

    for prerequisite, dependent in SKILL_DEPENDENCIES.get(career, []):
        if prerequisite in required_skills and dependent in required_skills:
            graph.add_edge(prerequisite, dependent)

    missing_skills = set(required_skills) - user_skill_set

    # Topological sorting places prerequisites before dependent skills.
    learning_order = list(nx.topological_sort(graph))

    roadmap = []

    for skill in learning_order:
        if skill not in missing_skills:
            continue

        prerequisites = list(graph.predecessors(skill))

        # Check which prerequisites the student has not learned yet.
        pending_prerequisites = [
            item for item in prerequisites
            if item in missing_skills
        ]

        if pending_prerequisites:
            status = "Learn prerequisites first"
            reason = (
                "Learn " + ", ".join(pending_prerequisites)
                + " before moving to this skill."
            )
        elif prerequisites:
            status = "Ready to learn"
            reason = "Your profile already includes its listed prerequisites."
        else:
            status = "Start here"
            reason = "This skill has no defined prerequisite in our career graph."

        roadmap.append({
            "step": len(roadmap) + 1,
            "skill": skill,
            "prerequisites": prerequisites,
            "status": status,
            "reason": reason,
        })

    return roadmap
