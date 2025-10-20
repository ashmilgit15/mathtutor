from django.contrib import admin
from .models import MathProblem, SolutionStep, ChatSession, ChatMessage, ExportLog

@admin.register(MathProblem)
class MathProblemAdmin(admin.ModelAdmin):
    list_display = ['id', 'problem_type', 'difficulty', 'created_at', 'solved_by_ai']
    list_filter = ['problem_type', 'difficulty', 'solved_by_ai', 'created_at']
    search_fields = ['problem_text', 'final_answer']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Problem Information', {
            'fields': ('problem_text', 'problem_type', 'difficulty', 'image')
        }),
        ('Solution', {
            'fields': ('solution_steps', 'final_answer', 'graph_data')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at', 'solved_by_ai', 'session_id'),
            'classes': ('collapse',)
        }),
    )

@admin.register(SolutionStep)
class SolutionStepAdmin(admin.ModelAdmin):
    list_display = ['problem', 'step_number', 'description']
    list_filter = ['problem__problem_type']
    search_fields = ['description', 'explanation']

@admin.register(ChatSession)
class ChatSessionAdmin(admin.ModelAdmin):
    list_display = ['session_id', 'problem', 'created_at', 'is_active']
    list_filter = ['is_active', 'created_at']
    search_fields = ['session_id']

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ['session', 'message_type', 'timestamp']
    list_filter = ['message_type', 'timestamp']
    search_fields = ['content']

@admin.register(ExportLog)
class ExportLogAdmin(admin.ModelAdmin):
    list_display = ['problem', 'export_type', 'exported_at']
    list_filter = ['export_type', 'exported_at']
