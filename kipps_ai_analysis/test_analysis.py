import json
from analyzer.analysis_service import ConversationAnalyzer

def test_analysis():
    # Load the login issue conversation
    with open('login_issue_conversation.json', 'r') as f:
        messages = json.load(f)
    
    # Create analyzer instance
    analyzer = ConversationAnalyzer()
    
    # Perform analysis
    results = analyzer.analyze_conversation(messages)
    
    # Print results
    print("=== Conversation Analysis Results ===")
    print(f"Overall Score: {results['overall_score']}%")
    print(f"Sentiment: {results['sentiment']}")
    print(f"Date: 11/8/2025")
    print()
    print("Detailed Metrics:")
    print(f"Clarity Score: {results['clarity_score']:.1%}")
    print(f"Relevance Score: {results['relevance_score']:.1%}")
    print(f"Accuracy Score: {results['accuracy_score']:.1%}")
    print(f"Completeness Score: {results['completeness_score']:.1%}")
    print(f"Empathy Score: {results['empathy_score']:.1%}")
    print(f"Average Response Time: {results['response_time_avg']} seconds")
    print(f"Resolution Rate: {results['resolution_rate']:.1%}")
    print(f"Escalation Needed: {'Yes' if results['escalation_needed'] else 'No'}")
    print(f"Fallback Count: {results['fallback_count']}")

if __name__ == "__main__":
    test_analysis()