from django.db import models

class Conversation(models.Model):
    title = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.title)

class Message(models.Model):
    CONVERSATION_SENDER_CHOICES = [
        ('user', 'User'),
        ('ai', 'AI'),
    ]
    
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name="messages")
    sender = models.CharField(max_length=20, choices=CONVERSATION_SENDER_CHOICES)
    text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        text_str = str(self.text)
        return f"{self.sender}: {text_str[:50]}..."

class ConversationAnalysis(models.Model):
    conversation = models.OneToOneField(Conversation, on_delete=models.CASCADE, related_name="analysis")
    
    # Conversation Quality Metrics
    clarity_score = models.FloatField()
    relevance_score = models.FloatField()
    accuracy_score = models.FloatField()
    completeness_score = models.FloatField()
    
    # Interaction Metrics
    sentiment = models.CharField(max_length=20)  # positive, neutral, negative
    empathy_score = models.FloatField()
    response_time_avg = models.FloatField()  # in seconds
    
    # Resolution Metrics
    resolution_rate = models.FloatField()
    escalation_needed = models.BooleanField()
    
    # AI Operations
    fallback_count = models.IntegerField()
    
    # Overall Score
    overall_score = models.FloatField()
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "Conversation Analysis"