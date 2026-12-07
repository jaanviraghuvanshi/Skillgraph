
from django.contrib import admin
from .models import (
    StudentProfile,
    CareerAnalysis,
    Skill,
    StudentSkill,
    LearningTopic,
    TopicProgress,
    AssessmentQuestion,
    AssessmentAttempt,
    AttemptAnswer,
)

admin.site.register(StudentProfile)
admin.site.register(CareerAnalysis)
admin.site.register(Skill)
admin.site.register(StudentSkill)
admin.site.register(LearningTopic)
admin.site.register(TopicProgress)
admin.site.register(AssessmentQuestion)
admin.site.register(AssessmentAttempt)
admin.site.register(AttemptAnswer)
