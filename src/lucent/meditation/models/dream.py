from django.conf import settings
from django.db import models
from django.utils import timezone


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
