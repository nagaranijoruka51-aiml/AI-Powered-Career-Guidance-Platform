from django.contrib import admin

from .models import (
    StudentProfile,
    Assessment,
    Recommendation,
    ChatHistory,
    Contact
)


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'mobile',
        'education',
        'college',
        'branch'
    )

    search_fields = (
        'user__username',
        'college',
        'branch'
    )


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'interest',
        'programming',
        'communication',
        'logical',
        'created_at'
    )

    list_filter = (
        'interest',
        'created_at'
    )


@admin.register(Recommendation)
class RecommendationAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'career',
        'created_at'
    )

    search_fields = (
        'career',
        'user__username'
    )


@admin.register(ChatHistory)
class ChatHistoryAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'question',
        'created_at'
    )

    search_fields = (
        'user__username',
        'question'
    )

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'subject',
        'created_at'
    )

    search_fields = (
        'name',
        'email'
    )
