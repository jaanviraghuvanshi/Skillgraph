
from django.db import models
from django.contrib.auth.models import User


# ==========================================
# 1. EXISTING STUDENT PROFILE
# ==========================================

class StudentProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )
    skills_text = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"


# ==========================================
# 2. EXISTING CAREER ANALYSIS HISTORY
# ==========================================

class CareerAnalysis(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='career_analyses'
    )
    career = models.CharField(max_length=100)
    skills = models.JSONField(default=list)
    score = models.PositiveIntegerField(default=0)
    matched_skills = models.JSONField(default=list)
    missing_skills = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.career} - {self.score}%"


# ==========================================
# 3. SKILL DATABASE
# ==========================================

class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    aliases = models.JSONField(default=list, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


# ==========================================
# 4. STUDENT SKILL PROFICIENCY
# ==========================================

class StudentSkill(models.Model):

    PROFICIENCY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='student_skills'
    )

    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE,
        related_name='student_records'
    )

    claimed_level = models.CharField(
        max_length=20,
        choices=PROFICIENCY_CHOICES,
        default='beginner'
    )

    assessed_level = models.CharField(
        max_length=20,
        choices=PROFICIENCY_CHOICES,
        blank=True,
        null=True
    )

    assessment_score = models.PositiveSmallIntegerField(
        default=0
    )

    last_assessed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'skill'],
                name='unique_student_skill'
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.skill.name}"


# ==========================================
# 5. LEARNING TOPICS AND SUBTOPICS
# ==========================================

class LearningTopic(models.Model):

    DIFFICULTY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE,
        related_name='topics'
    )

    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='subtopics'
    )

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    difficulty = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        default='beginner'
    )

    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.skill.name} - {self.title}"


# ==========================================
# 6. STUDENT TOPIC PROGRESS
# ==========================================

class TopicProgress(models.Model):

    STATUS_CHOICES = [
        ('not_started', 'Not Started'),
        ('pending', 'Pending Verification'),
        ('needs_revision', 'Needs Revision'),
        ('verified', 'Verified'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='topic_progress'
    )

    topic = models.ForeignKey(
        LearningTopic,
        on_delete=models.CASCADE,
        related_name='student_progress'
    )

    self_reported_completed = models.BooleanField(
        default=False
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='not_started'
    )

    latest_score = models.PositiveSmallIntegerField(default=0)
    best_score = models.PositiveSmallIntegerField(default=0)

    attempts_count = models.PositiveIntegerField(default=0)

    weak_areas = models.JSONField(default=list, blank=True)

    last_attempt_at = models.DateTimeField(
        null=True,
        blank=True
    )

    verified_at = models.DateTimeField(
        null=True,
        blank=True
    )

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'topic'],
                name='unique_student_topic_progress'
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.topic.title}"


# ==========================================
# 7. ASSESSMENT QUESTION BANK
# ==========================================

class AssessmentQuestion(models.Model):

    QUESTION_TYPES = [
        ('mcq', 'Multiple Choice'),
        ('true_false', 'True or False'),
    ]

    DIFFICULTY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE,
        related_name='questions'
    )

    topic = models.ForeignKey(
        LearningTopic,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='questions'
    )

    question_type = models.CharField(
        max_length=20,
        choices=QUESTION_TYPES,
        default='mcq'
    )

    question_text = models.TextField()
    options = models.JSONField(default=list)

    correct_answer = models.CharField(max_length=500)
    explanation = models.TextField(blank=True)

    difficulty = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        default='beginner'
    )

    points = models.PositiveSmallIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.skill.name} - {self.question_text[:50]}"


# ==========================================
# 8. ASSESSMENT ATTEMPTS
# ==========================================

class AssessmentAttempt(models.Model):

    ASSESSMENT_TYPES = [
        ('initial', 'Initial Skill Assessment'),
        ('topic', 'Topic Assessment'),
    ]

    PROFICIENCY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='assessment_attempts'
    )

    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE,
        related_name='assessment_attempts'
    )

    topic = models.ForeignKey(
        LearningTopic,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assessment_attempts'
    )

    assessment_type = models.CharField(
        max_length=20,
        choices=ASSESSMENT_TYPES
    )

    claimed_level = models.CharField(
        max_length=20,
        choices=PROFICIENCY_CHOICES,
        blank=True
    )

    score = models.PositiveSmallIntegerField(default=0)
    total_questions = models.PositiveIntegerField(default=0)
    correct_answers = models.PositiveIntegerField(default=0)

    passed = models.BooleanField(default=False)

    weak_areas = models.JSONField(default=list, blank=True)

    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-completed_at']

    def __str__(self):
        return (
            f"{self.user.username} - {self.skill.name} "
            f"- {self.score}%"
        )


# ==========================================
# 9. INDIVIDUAL ASSESSMENT ANSWERS
# ==========================================

class AttemptAnswer(models.Model):

    attempt = models.ForeignKey(
        AssessmentAttempt,
        on_delete=models.CASCADE,
        related_name='answers'
    )

    question = models.ForeignKey(
        AssessmentQuestion,
        on_delete=models.CASCADE,
        related_name='attempt_answers'
    )

    selected_answer = models.TextField(blank=True)

    is_correct = models.BooleanField(default=False)

    awarded_points = models.PositiveSmallIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['attempt', 'question'],
                name='unique_question_per_attempt'
            )
        ]

    def __str__(self):
        return f"Attempt {self.attempt_id} - Question {self.question_id}"
