from datetime import timedelta

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class MeditationType(models.Model):
    """A meditation type such as mindfulness or guided meditation."""

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.name


class MeditationSession(models.Model):
    """A single meditation session."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="meditation_sessions",
    )
    meditation_type = models.ForeignKey(
        MeditationType,
        on_delete=models.PROTECT,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    note = models.TextField(blank=True)
    timer_id = models.UUIDField(null=True, editable=False)
    duration = models.DurationField(
        validators=[
            MinValueValidator(
                timedelta.resolution,
                message="Session duration must be greater than zero.",
            ),
        ],
    )

    class Meta:
        constraints = (
            models.CheckConstraint(
                condition=models.Q(duration__gt=timedelta(0)),
                name="meditation_session_duration_positive",
            ),
            models.UniqueConstraint(
                fields=("user", "timer_id"),
                name="meditation_session_unique_timer",
            ),
        )
