
from .models import LearningTopic, TopicProgress


def get_recommendations(user, limit=6):
    topics = LearningTopic.objects.filter(
        is_active=True,
        subtopics__isnull=True
    ).select_related("skill").distinct()

    recommendations = []

    for topic in topics:
        progress = TopicProgress.objects.filter(
            user=user,
            topic=topic
        ).first()

        if progress and progress.status == "verified":
            continue

        if progress and progress.status == "needs_revision":
            recommendations.append({
                "topic": topic,
                "priority": 1,
                "title": "Revise this topic",
                "reason": "Your previous assessment identified weak areas: "
                          + ", ".join(progress.weak_areas[:3]),
                "action": "Retake Assessment",
            })

        elif progress and progress.status == "pending":
            recommendations.append({
                "topic": topic,
                "priority": 2,
                "title": "Verify your learning",
                "reason": "You marked this topic as completed. Take its assessment.",
                "action": "Take Assessment",
            })

        else:
            recommendations.append({
                "topic": topic,
                "priority": 3,
                "title": "Start learning",
                "reason": "This topic has not been verified yet.",
                "action": "Start Assessment",
            })

    recommendations.sort(key=lambda item: item["priority"])

    return recommendations[:limit]
