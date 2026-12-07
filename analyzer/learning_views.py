
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from .recommendation_engine import get_recommendations

from .models import (
    Skill,
    LearningTopic,
    StudentSkill,
    TopicProgress,
    AssessmentQuestion,
    AssessmentAttempt,
    AttemptAnswer,
)


@login_required
def learning_dashboard(request):
    skills = Skill.objects.filter(is_active=True).order_by("name")

    skill_data = []

    # Calculate progress for each skill using only subtopics
    for skill in skills:
        total = LearningTopic.objects.filter(
            skill=skill,
            is_active=True,
            subtopics__isnull=True
        ).distinct().count()

        verified = TopicProgress.objects.filter(
            user=request.user,
            topic__skill=skill,
            topic__is_active=True,
            topic__subtopics__isnull=True,
            status="verified"
        ).count()

        percentage = round((verified / total) * 100) if total else 0

        skill_data.append({
            "skill": skill,
            "total": total,
            "verified": verified,
            "percentage": percentage,
        })

    # Overall verified progress
    total_topics = LearningTopic.objects.filter(
        is_active=True,
        subtopics__isnull=True
    ).distinct().count()

    verified_topics = TopicProgress.objects.filter(
        user=request.user,
        status="verified",
        topic__is_active=True,
        topic__subtopics__isnull=True
    ).count()

    overall_progress = (
        round((verified_topics / total_topics) * 100)
        if total_topics else 0
    )

    # Recent assessment attempts
    recent_attempts = AssessmentAttempt.objects.filter(
        user=request.user
    ).select_related("skill", "topic").order_by("-completed_at")[:10]

    # Personalized recommendations
    recommendations = get_recommendations(request.user)

    return render(request, "analyzer/learning_dashboard.html", {
        "skill_data": skill_data,
        "overall_progress": overall_progress,
        "verified_topics": verified_topics,
        "total_topics": total_topics,
        "recent_attempts": recent_attempts,
        "recommendations": recommendations,
    })


@login_required
def skill_learning(request, skill_id):
    skill = get_object_or_404(
        Skill,
        id=skill_id,
        is_active=True
    )

    topics = LearningTopic.objects.filter(
        skill=skill,
        parent__isnull=True,
        is_active=True
    ).prefetch_related("subtopics")

    for topic in topics:
        topic.progress = TopicProgress.objects.filter(
            user=request.user,
            topic=topic,
        ).first()

        for subtopic in topic.subtopics.all():
            subtopic.progress = TopicProgress.objects.filter(
                user=request.user,
                topic=subtopic,
            ).first()

    student_skill = StudentSkill.objects.filter(
        user=request.user,
        skill=skill
    ).first()

    return render(request, "analyzer/skill_learning.html", {
        "skill": skill,
        "topics": topics,
        "student_skill": student_skill,
    })


@login_required
def mark_topic_complete(request, topic_id):
    if request.method != "POST":
        return redirect("learning_dashboard")

    topic = get_object_or_404(
        LearningTopic,
        id=topic_id,
        is_active=True
    )

    progress, _ = TopicProgress.objects.get_or_create(
        user=request.user,
        topic=topic
    )

    progress.self_reported_completed = True

    if progress.status != "verified":
        progress.status = "pending"

    progress.save()

    return redirect("skill_learning", skill_id=topic.skill_id)


@login_required
def take_assessment(request, skill_id, topic_id=None):
    skill = get_object_or_404(
        Skill,
        id=skill_id,
        is_active=True
    )

    topic = None

    if topic_id is not None:
        topic = get_object_or_404(
            LearningTopic,
            id=topic_id,
            skill=skill,
            is_active=True
        )

    questions = AssessmentQuestion.objects.filter(
        skill=skill,
        topic=topic,
        is_active=True
    ).order_by("id")

    if not questions.exists():
        return render(request, "analyzer/assessment.html", {
            "error": "No questions are available for this assessment yet.",
            "skill": skill,
            "topic": topic,
        })

    if request.method == "POST":
        claimed_level = request.POST.get(
            "claimed_level",
            "beginner"
        )

        total_points = 0
        earned_points = 0
        correct_count = 0
        weak_areas = []

        attempt = AssessmentAttempt.objects.create(
            user=request.user,
            skill=skill,
            topic=topic,
            assessment_type="topic" if topic else "initial",
            claimed_level=claimed_level if topic is None else "",
            total_questions=questions.count(),
        )

        for question in questions:
            selected = request.POST.get(
                f"question_{question.id}",
                ""
            ).strip()

            is_correct = selected == question.correct_answer

            points = question.points
            total_points += points

            awarded = points if is_correct else 0
            earned_points += awarded

            if is_correct:
                correct_count += 1
            else:
                weak_areas.append(question.question_text)

            AttemptAnswer.objects.create(
                attempt=attempt,
                question=question,
                selected_answer=selected,
                is_correct=is_correct,
                awarded_points=awarded,
            )

        score = (
            round((earned_points / total_points) * 100)
            if total_points else 0
        )

        # Current passing threshold: 50%
        passed = score >= 50

        attempt.score = score
        attempt.correct_answers = correct_count
        attempt.passed = passed
        attempt.weak_areas = weak_areas
        attempt.save()

        # Update initial skill assessment
        if topic is None:
            if score < 50:
                assessed_level = "beginner"
            elif score < 100:
                assessed_level = "intermediate"
            else:
                assessed_level = "advanced"

            StudentSkill.objects.update_or_create(
                user=request.user,
                skill=skill,
                defaults={
                    "claimed_level": claimed_level,
                    "assessed_level": assessed_level,
                    "assessment_score": score,
                    "last_assessed_at": timezone.now(),
                }
            )

        # Update topic learning progress
        else:
            progress, _ = TopicProgress.objects.get_or_create(
                user=request.user,
                topic=topic
            )

            progress.latest_score = score
            progress.best_score = max(
                progress.best_score,
                score
            )
            progress.attempts_count += 1
            progress.weak_areas = weak_areas
            progress.last_attempt_at = timezone.now()

            if passed:
                progress.status = "verified"
                progress.verified_at = timezone.now()
            else:
                progress.status = "needs_revision"
                progress.verified_at = None

            progress.save()

        return render(request, "analyzer/assessment_result.html", {
            "attempt": attempt,
            "skill": skill,
            "topic": topic,
            "score": score,
            "passed": passed,
            "weak_areas": weak_areas,
            "questions": questions,
        })

    return render(request, "analyzer/assessment.html", {
        "skill": skill,
        "topic": topic,
        "questions": questions,
    })


@login_required
def learning_history(request):
    attempts = AssessmentAttempt.objects.filter(
        user=request.user
    ).select_related("skill", "topic")

    progress_records = TopicProgress.objects.filter(
        user=request.user
    ).select_related("topic", "topic__skill")

    career_records = request.user.career_analyses.all()

    return render(request, "analyzer/learning_history.html", {
        "attempts": attempts,
        "progress_records": progress_records,
        "career_records": career_records,
    })
