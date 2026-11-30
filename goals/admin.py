from django.contrib import admin
from .models import LearningGoal, Milestone


class MilestoneInline(admin.TabularInline):
    model = Milestone
    extra = 1


@admin.register(LearningGoal)
class LearningGoalAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'skill', 'status', 'target_date')
    list_filter = ('status', 'created_at')
    search_fields = ('title', 'user__username', 'skill__name')
    inlines = [MilestoneInline]


admin.site.register(Milestone)