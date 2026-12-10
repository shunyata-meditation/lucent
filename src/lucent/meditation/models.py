from datetime import timedelta

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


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


class Dream(models.Model):
    """A dream recorded by a user."""

    class Lucidity(models.IntegerChoices):
        NOT_LUCID = 0, "Not lucid"
        SUSPECTED = 1, "Suspected I was dreaming"
        BRIEFLY_LUCID = 2, "Briefly lucid"
        LUCID = 3, "Lucid"
        SUSTAINED = 4, "Sustained lucidity"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="dreams",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    dreamed_on = models.DateField(default=timezone.localdate)
    title = models.CharField(max_length=100)
    lucidity = models.PositiveSmallIntegerField(
        choices=Lucidity.choices,
        default=Lucidity.NOT_LUCID,
    )
    dream_description = models.TextField(blank=True)
    tags = models.JSONField(default=list, blank=True)

    class Meta:
        constraints = (
            models.CheckConstraint(
                condition=models.Q(lucidity__range=(0, 4)),
                name="meditation_dream_lucidity_range",
            ),
        )
