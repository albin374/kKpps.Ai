from django.core.management.base import BaseCommand
from django.utils import timezone
from analyzer.models import Conversation, ConversationAnalysis
from analyzer.analysis_service import ConversationAnalyzer

class Command(BaseCommand):
    help = 'Run daily analysis on all conversations that haven\'t been analyzed yet'

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS(f'Starting daily analysis at {timezone.now()}')  # type: ignore
        )
        
        # Get all conversations without analysis
        unanalyzed_conversations = Conversation.objects.filter(analysis__isnull=True)  # type: ignore
        
        self.stdout.write(
            self.style.SUCCESS(f'Found {unanalyzed_conversations.count()} conversations to analyze')  # type: ignore
        )
        
        analyzer = ConversationAnalyzer()
        analyzed_count = 0
        
        for conversation in unanalyzed_conversations:
            try:
                # Get messages
                messages = conversation.messages.all()
                
                # Format messages for analysis
                formatted_messages = [
                    {'sender': msg.sender, 'message': msg.text} 
                    for msg in messages
                ]
                
                # Perform analysis
                analysis_results = analyzer.analyze_conversation(formatted_messages)
                
                # Save analysis results
                ConversationAnalysis.objects.create(  # type: ignore
                    conversation=conversation,
                    **analysis_results
                )
                
                self.stdout.write(
                    self.style.SUCCESS(f'Analyzed conversation: {conversation.title}')  # type: ignore
                )
                analyzed_count += 1
                
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Error analyzing conversation {conversation.id}: {str(e)}')  # type: ignore
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'Daily analysis completed at {timezone.now()}. Analyzed {analyzed_count} conversations.')  # type: ignore
        )