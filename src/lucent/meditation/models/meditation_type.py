from django.db import models


class MeditationType(models.Model):
    """A meditation type such as mindfulness or guided meditation."""

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.name
