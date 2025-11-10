# Kipps.AI Post-Conversation Analysis System

This Django application performs automated post-conversation analysis on chat messages between AI agents and human users, storing the results in a database.

## Features

1. **Post-Conversation Analysis**: Analyzes chat conversations using 10+ parameters including clarity, relevance, sentiment, empathy, and more.
2. **Django REST API**: Provides endpoints for uploading conversations, triggering analysis, and retrieving results.
3. **Web Interface**: User-friendly web interface for uploading conversations, viewing reports, and analyzing data.
4. **Automated Daily Analysis**: Uses management commands that can be scheduled with Windows Task Scheduler or cron for automated analysis.
5. **Database Storage**: Stores conversations and analysis results in SQLite database.

## Requirements

- Python 3.8+
- Django 4.2+
- Django REST Framework
- TextBlob for sentiment analysis

## Setup Instructions

1. **Clone the repository** (if applicable) or navigate to the project directory:
   ```bash
   cd kipps_ai_analysis
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Download NLTK data for TextBlob**:
   ```bash
   python -m textblob.download_corpora
   ```

4. **Run database migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

6. **Set up automated daily analysis**:
   
   On Windows, use Task Scheduler to run daily:
   ```bash
   python manage.py run_daily_analysis
   ```
   
   On Linux/Unix systems, you can use cron:
   ```bash
   0 0 * * * cd /path/to/kipps_ai_analysis && python manage.py run_daily_analysis
   ```

7. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

## Web Interface

The application includes a user-friendly web interface accessible at `http://127.0.0.1:8000/` with the following pages:

1. **Home Page** (`/`) - Overview of the system and navigation
2. **Upload Page** (`/upload/`) - Upload JSON conversation files
3. **Reports Page** (`/reports/`) - View and analyze conversation reports

## API Endpoints

### Upload a Conversation
```
POST /api/conversations/
```

**Request Body (JSON)**:
```json
{
  "title": "Order Inquiry",
  "conversation": [
    {"sender": "user", "message": "Hi, I need help with my order."},
    {"sender": "ai", "message": "Sure, can you please share your order ID?"},
    {"sender": "user", "message": "It's 12345."},
    {"sender": "ai", "message": "Thanks! Your order has been shipped and will arrive tomorrow."}
  ]
}
```

**Or upload via file**:
```
POST /api/conversations/
Content-Type: multipart/form-data

file: sample_conversation.json
title: Order Inquiry
```

### Trigger Analysis
```
POST /api/analyse/{conversation_id}/
```

### Get Analysis Results
```
GET /api/reports/
```

### Get Specific Analysis
```
GET /api/reports/{analysis_id}/
```

## Analysis Parameters

The system analyzes conversations based on these parameters:

1. **Clarity**: Was the response clear and easy to understand?
2. **Relevance**: Did the AI stay on topic?
3. **Accuracy**: Were responses factually correct?
4. **Completeness**: Did the AI provide a complete answer?
5. **Sentiment**: User sentiment (positive, neutral, negative)
6. **Empathy**: Did AI respond empathetically when needed?
7. **Response Time**: Average time difference between messages
8. **Resolution Rate**: Was the issue resolved in the conversation?
9. **Escalation Need**: Should this chat be escalated to a human?
10. **Fallback Frequency**: Count of fallback responses ("I don't know")
11. **Overall Score**: Final score based on key parameters

## Automated Daily Analysis Setup

The system includes a daily analysis command that automatically analyzes all new conversations.

To run the daily analysis manually:
```bash
python manage.py run_daily_analysis
```

To schedule this command:

### On Windows (using Task Scheduler):
1. Open Task Scheduler
2. Create a new task
3. Set trigger to daily at your preferred time
4. Set action to run program: `python`
5. Set arguments to: `manage.py run_daily_analysis`
6. Set start in directory to your project path

### On Linux/Unix (using cron):
Add this line to your crontab (`crontab -e`):
```bash
0 0 * * * cd /path/to/kipps_ai_analysis && python manage.py run_daily_analysis
```

The command runs daily and processes all conversations that haven't been analyzed yet.

## Database Models

### Conversation
- `title`: Conversation title
- `created_at`: Timestamp when conversation was created

### Message
- `conversation`: Foreign key to Conversation
- `sender`: Either "user" or "ai"
- `text`: Message content
- `timestamp`: When message was sent

### ConversationAnalysis
- `conversation`: One-to-one relationship with Conversation
- `clarity_score`: Float (0-1)
- `relevance_score`: Float (0-1)
- `accuracy_score`: Float (0-1)
- `completeness_score`: Float (0-1)
- `sentiment`: String ("positive", "neutral", "negative")
- `empathy_score`: Float (0-1)
- `response_time_avg`: Float (seconds)
- `resolution_rate`: Float (0-1)
- `escalation_needed`: Boolean
- `fallback_count`: Integer
- `overall_score`: Float (0-1)
- `created_at`: Timestamp when analysis was created

## Testing the API

You can test the API using curl or any HTTP client:

1. Upload a conversation:
   ```bash
   curl -X POST http://127.0.0.1:8000/api/conversations/ \
        -H "Content-Type: application/json" \
        -d '{"title": "Test Conversation", "conversation": [{"sender": "user", "message": "Hello"}, {"sender": "ai", "message": "Hi there!"}]}'
   ```

2. Trigger analysis:
   ```bash
   curl -X POST http://127.0.0.1:8000/api/analyse/1/
   ```

3. Get analysis results:
   ```bash
   curl -X GET http://127.0.0.1:8000/api/reports/
   ```

## Admin Interface

Access the Django admin interface at `http://127.0.0.1:8000/admin/` to view and manage conversations and analysis results.

## Architecture Overview

The system follows a modular architecture:

1. **Models**: Define the database schema for conversations, messages, and analysis results
2. **Analysis Service**: Contains the business logic for analyzing conversations
3. **Serializers**: Handle data serialization for the REST API
4. **Views**: Implement the API endpoints and web pages
5. **Management Commands**: Automate daily analysis tasks
6. **Templates**: Provide the web interface
7. **Admin**: Provide administrative interface for data management

The analysis service uses heuristic algorithms and NLP techniques to evaluate conversation quality across multiple dimensions.