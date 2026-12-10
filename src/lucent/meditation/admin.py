from django.contrib import admin

from .models import MeditationSession, MeditationType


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
