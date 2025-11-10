import json
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404, render
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from django.http import JsonResponse
from .models import Conversation, Message, ConversationAnalysis
from .serializers import ConversationSerializer, MessageSerializer, ConversationAnalysisSerializer
from .analysis_service import ConversationAnalyzer

def index(request):
    """
    Render the main index page
    """
    return render(request, 'index.html')

def upload_page(request):
    """
    Render the upload page
    """
    return render(request, 'upload.html')

def reports_page(request):
    """
    Render the reports page
    """
    return render(request, 'reports.html')

@api_view(['POST'])
def upload_conversation(request):
    """
    Upload a chat conversation via JSON data or file upload
    """
    try:
        if 'file' in request.FILES:
            # Handle file upload
            file = request.FILES['file']
            try:
                data = json.load(file)
            except json.JSONDecodeError:
                return Response(
                    {'error': 'Invalid JSON file'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
        elif 'conversation' in request.data:
            # Handle JSON data in request body
            data = request.data['conversation']
        else:
            return Response(
                {'error': 'No conversation data provided'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Validate data format
        if not isinstance(data, list):
            return Response(
                {'error': 'Conversation data must be a list of messages'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create conversation
        conversation_title = request.data.get('title', 'Untitled Conversation')
        conversation = Conversation.objects.create(title=conversation_title)  # type: ignore
        
        # Create messages
        for msg_data in data:
            if 'sender' not in msg_data or 'message' not in msg_data:
                conversation.delete()  # Clean up
                return Response(
                    {'error': 'Each message must have sender and message fields'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            Message.objects.create(  # type: ignore
                conversation=conversation,
                sender=msg_data['sender'],
                text=msg_data['message']
            )
        
        serializer = ConversationSerializer(conversation)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        return Response(
            {'error': str(e)}, 
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['POST'])
def analyze_conversation(request, conversation_id):
    """
    Trigger analysis on a conversation
    """
    conversation = get_object_or_404(Conversation, id=conversation_id)
    
    # Check if already analyzed
    if hasattr(conversation, 'analysis'):
        return Response(
            {'error': 'Conversation already analyzed'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Get messages
    messages = conversation.messages.all()
    if not messages:
        return Response(
            {'error': 'No messages found in conversation'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Format messages for analysis
    formatted_messages = [
        {'sender': msg.sender, 'message': msg.text} 
        for msg in messages
    ]
    
    # Perform analysis
    analyzer = ConversationAnalyzer()
    analysis_results = analyzer.analyze_conversation(formatted_messages)
    
    # Save analysis results
    analysis = ConversationAnalysis.objects.create(  # type: ignore
        conversation=conversation,
        **analysis_results
    )
    
    serializer = ConversationAnalysisSerializer(analysis)
    return Response(serializer.data, status=status.HTTP_201_CREATED)

@api_view(['GET'])
def list_analyses(request):
    """
    List all conversation analysis results
    """
    analyses = ConversationAnalysis.objects.all().order_by('-created_at')  # type: ignore
    serializer = ConversationAnalysisSerializer(analyses, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def get_analysis(request, analysis_id):
    """
    Get a specific analysis result
    """
    analysis = get_object_or_404(ConversationAnalysis, id=analysis_id)
    serializer = ConversationAnalysisSerializer(analysis)
    return Response(serializer.data)