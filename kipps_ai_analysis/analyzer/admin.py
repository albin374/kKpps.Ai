from django.contrib import admin
from .models import Conversation, Message, ConversationAnalysis

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)
    list_filter = ('created_at',)

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('conversation', 'sender', 'text', 'timestamp')
    list_filter = ('sender', 'timestamp')
    search_fields = ('text',)

@admin.register(ConversationAnalysis)
class ConversationAnalysisAdmin(admin.ModelAdmin):
    list_display = (
        'conversation', 'clarity_score', 'relevance_score', 
        'sentiment', 'overall_score', 'created_at'
    )
    list_filter = ('sentiment', 'created_at')
    search_fields = ('conversation__title',)