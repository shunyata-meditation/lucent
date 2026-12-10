from django import forms
from django.contrib import admin

from .models import Dream, MeditationSession, MeditationType


@admin.register(MeditationType)
class MeditationTypeAdmin(admin.ModelAdmin):
    ordering = ("name",)
    search_fields = ("name",)


@admin.register(MeditationSession)
class MeditationSessionAdmin(admin.ModelAdmin):
    list_display = ("user", "meditation_type", "duration", "created_at")
    list_filter = ("meditation_type", "created_at")
    search_fields = ("user__username", "meditation_type__name")
    autocomplete_fields = ("user", "meditation_type")
    readonly_fields = ("created_at", "updated_at")
    ordering = ("-created_at",)


class DreamAdminForm(forms.ModelForm):
    class Meta:
        model = Dream
        fields = "__all__"

    def clean_tags(self):
        tags = self.cleaned_data["tags"]
        return [] if tags is None else tags


@admin.register(Dream)
class DreamAdmin(admin.ModelAdmin):
    form = DreamAdminForm
    list_display = ("title", "user", "dreamed_on", "lucidity")
    list_filter = ("lucidity", "dreamed_on")
    search_fields = ("title", "user__username", "dream_description")
    autocomplete_fields = ("user",)
    readonly_fields = ("created_at", "updated_at")
    ordering = ("-dreamed_on", "-created_at")
