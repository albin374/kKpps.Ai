from rest_framework import serializers
from .models import Conversation, Message, ConversationAnalysis

class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['id', 'sender', 'text', 'timestamp']
        read_only_fields = ['id', 'timestamp']

class ConversationSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True)
    
    class Meta:
        model = Conversation
        fields = ['id', 'title', 'created_at', 'messages']
        read_only_fields = ['id', 'created_at']

class ConversationAnalysisSerializer(serializers.ModelSerializer):
    conversation_title = serializers.CharField(source='conversation.title', read_only=True)
    
    class Meta:
        model = ConversationAnalysis
        fields = [
            'id', 'conversation', 'conversation_title',
            'clarity_score', 'relevance_score', 'accuracy_score', 'completeness_score',
            'sentiment', 'empathy_score', 'response_time_avg',
            'resolution_rate', 'escalation_needed', 'fallback_count',
            'overall_score', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']