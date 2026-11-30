
from django.db import models
from django.conf import settings
from skills.models import Skill


class LearningGoal(models.Model):

    STATUS_CHOICES = [
        ('Not Started', 'Not Started'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='learning_goals'
    )

    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE,
        related_name='learning_goals'
    )

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    target_date = models.DateField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Not Started'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def progress(self):
        total = self.milestones.count()

        if total == 0:
            return 0

        completed = self.milestones.filter(
            is_completed=True
        ).count()

        return int((completed / total) * 100)


class Milestone(models.Model):

    goal = models.ForeignKey(
        LearningGoal,
        on_delete=models.CASCADE,
        related_name='milestones'
    )

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    due_date = models.DateField(null=True, blank=True)

    is_completed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
