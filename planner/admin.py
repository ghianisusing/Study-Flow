from django.contrib import admin

from .models import Assignment, Subject, UserProfile


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "color", "created_at")
    search_fields = ("name", "user__username")
    list_filter = ("created_at",)


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ("title", "subject", "due_date", "completed", "created_at")
    search_fields = ("title", "description", "subject__name")
    list_filter = ("completed", "due_date", "created_at")


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "dark_mode", "due_soon_days")
