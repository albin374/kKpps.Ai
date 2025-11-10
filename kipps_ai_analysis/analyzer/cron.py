from django.utils import timezone
from .models import Conversation, ConversationAnalysis
from .analysis_service import ConversationAnalyzer

def run_daily_analysis():
    """
    Run daily analysis on all conversations that haven't been analyzed yet
    """
    print(f"Starting daily analysis at {timezone.now()}")
    
    # Get all conversations without analysis
    unanalyzed_conversations = Conversation.objects.filter(analysis__isnull=True)  # type: ignore
    
    print(f"Found {unanalyzed_conversations.count()} conversations to analyze")
    
    analyzer = ConversationAnalyzer()
    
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
            
            print(f"Analyzed conversation: {conversation.title}")
            
        except Exception as e:
            print(f"Error analyzing conversation {conversation.id}: {str(e)}")
    
    print(f"Daily analysis completed at {timezone.now()}")