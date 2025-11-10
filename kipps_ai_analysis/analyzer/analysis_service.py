import re
import time
import random
from textblob import TextBlob
from typing import List, Dict, Any
from datetime import datetime

class ConversationAnalyzer:
    """
    Service class to perform post-conversation analysis on chat messages
    """
    
    def __init__(self):
        
        self.positive_keywords = [
            'thank', 'thanks', 'great', 'good', 'perfect', 'excellent', 'awesome', 
            'wonderful', 'amazing', 'happy', 'pleased', 'satisfied', 'love', 'helpful',
            'fantastic', 'brilliant', 'outstanding', 'superb'
        ]
        self.negative_keywords = [
            'angry', 'frustrated', 'disappointed', 'upset', 'annoyed', 'confused',
            'confusing', 'problem', 'issue', 'wrong', 'bad', 'terrible', 'awful',
            'hate', 'dislike', 'unhappy', 'dissatisfied', 'useless', 'waste', 'horrible',
            'stupid', 'idiot', 'dumb', 'ridiculous'
        ]
        self.empathy_keywords = [
            'understand', 'understanding', 'sorry', 'apologize', 'apologies',
            'empathy', 'empathize', 'concern', 'concerned', 'care', 'caring',
            'feel your pain', 'i understand', 'i see', 'i realize', 'i know how you feel'
        ]
        self.resolution_keywords = [
            'resolved', 'solved', 'fixed', 'done', 'completed', 'finished',
            'thank you', 'thanks', 'perfect', 'great', 'excellent', 'that worked',
            'it worked', 'problem solved', 'issue resolved', 'all set'
        ]
        self.escalation_keywords = [
            'manager', 'supervisor', 'human', 'agent', 'representative',
            'can\'t help', 'not able', 'unable to', 'frustrated', 'angry',
            'transfer', 'escalate', 'speak to', 'talk to', 'need help from'
        ]
        self.fallback_phrases = [
            "i don't know", "i'm not sure", "not sure", "i can't", "cannot help",
            "unable to", "don't understand", "can you repeat", "what do you mean",
            "let me check", "i don't have that information", "i don't understand",
            "i'm confused", "i'm not following"
        ]
        
    def analyze_conversation(self, messages: List[Dict[str, str]]) -> Dict[str, Any]:
        """
        Perform comprehensive analysis on a conversation
        
        Args:
            messages: List of message dictionaries with 'sender' and 'message' keys
            
        Returns:
            Dictionary containing all analysis metrics
        """
        # Initialize scores
        scores = {
            'clarity_score': 0.0,
            'relevance_score': 0.0,
            'accuracy_score': 0.0,
            'completeness_score': 0.0,
            'sentiment': 'neutral',
            'empathy_score': 0.0,
            'response_time_avg': 0.0,
            'resolution_rate': 0.0,
            'escalation_needed': False,
            'fallback_count': 0,
            'overall_score': 0.0
        }
        
        # Perform individual analyses
        scores['clarity_score'] = self._analyze_clarity(messages)
        scores['relevance_score'] = self._analyze_relevance(messages)
        scores['accuracy_score'] = self._analyze_accuracy(messages)
        scores['completeness_score'] = self._analyze_completeness(messages)
        scores['sentiment'] = self._analyze_sentiment(messages)
        scores['empathy_score'] = self._analyze_empathy(messages)
        scores['response_time_avg'] = self._analyze_response_time(messages)
        scores['resolution_rate'] = self._analyze_resolution(messages)
        scores['escalation_needed'] = self._analyze_escalation_need(messages)
        scores['fallback_count'] = self._count_fallbacks(messages)
        
        # Calculate overall score (average of key metrics)
        key_metrics = [
            scores['clarity_score'],
            scores['relevance_score'],
            scores['accuracy_score'],
            scores['completeness_score'],
            scores['empathy_score'],
            scores['resolution_rate']
        ]
        scores['overall_score'] = sum(key_metrics) / len(key_metrics) if key_metrics else 0.0
        
        # Convert to percentage
        scores['overall_score'] = round(scores['overall_score'] * 100, 1)
        
        return scores
    
    def _analyze_clarity(self, messages: List[Dict[str, str]]) -> float:
        """
        Analyze clarity of AI responses based on sentence structure and complexity
        """
        ai_messages = [msg['message'] for msg in messages if msg['sender'] == 'ai']
        if not ai_messages:
            return 0.0
            
        clarity_scores = []
        for message in ai_messages:
            # Simple heuristic: shorter sentences are clearer
            sentences = re.split(r'[.!?]+', message)
            # Remove empty sentences
            sentences = [s for s in sentences if s.strip()]
            
            if not sentences:
                clarity_scores.append(0.0)
                continue
                
            avg_sentence_length = sum(len(sentence.split()) for sentence in sentences) / len(sentences)
            
            # Score inversely related to sentence length (capped at 25 words per sentence for ideal clarity)
            clarity = max(0, 1 - (avg_sentence_length / 25))
            clarity_scores.append(clarity)
            
        return sum(clarity_scores) / len(clarity_scores) if clarity_scores else 0.0
    
    def _analyze_relevance(self, messages: List[Dict[str, str]]) -> float:
        """
        Analyze relevance of AI responses to user queries
        """
        if len(messages) < 2:
            return 0.8  # Default score if not enough messages
            
        relevance_scores = []
        
        # For each user message, check if the next AI response is relevant
        for i in range(len(messages) - 1):
            if messages[i]['sender'] == 'user' and messages[i+1]['sender'] == 'ai':
                user_msg = messages[i]['message'].lower()
                ai_msg = messages[i+1]['message'].lower()
                
                # Simple relevance check: does the AI response contain words from the user message?
                user_words = set(user_msg.split())
                ai_words = set(ai_msg.split())
                
                if user_words and ai_words:
                    # Calculate overlap ratio
                    overlap = len(user_words.intersection(ai_words))
                    relevance = min(1.0, overlap / max(1, len(user_words) * 0.5))
                    relevance_scores.append(relevance)
        
        return sum(relevance_scores) / len(relevance_scores) if relevance_scores else 0.8
    
    def _analyze_accuracy(self, messages: List[Dict[str, str]]) -> float:
        """
        Analyze factual accuracy of AI responses
        """
        # For now, we'll use a heuristic based on message quality
        # In a real implementation, this would involve fact-checking against a knowledge base
       
        ai_messages = [msg['message'] for msg in messages if msg['sender'] == 'ai']
        if not ai_messages:
            return 0.9
            
        accuracy_scores = []
        
        for message in ai_messages:
            # Check for uncertainty phrases that might indicate lower accuracy
            uncertain_phrases = [
                "i think", "maybe", "possibly", "perhaps", "i believe", 
                "as far as i know", "to my knowledge", "i assume"
            ]
            
            uncertainty_count = sum(1 for phrase in uncertain_phrases if phrase in message.lower())
            
            # Score inversely related to uncertainty
            accuracy = max(0.5, 1.0 - (uncertainty_count * 0.1))
            accuracy_scores.append(accuracy)
            
        return sum(accuracy_scores) / len(accuracy_scores) if accuracy_scores else 0.9
    
    def _analyze_completeness(self, messages: List[Dict[str, str]]) -> float:
        """
        Analyze completeness of AI responses
        """
        ai_messages = [msg['message'] for msg in messages if msg['sender'] == 'ai']
        if not ai_messages:
            return 0.0
            
        completeness_scores = []
        for message in ai_messages:
            # Simple heuristic: longer responses are more complete (up to a point)
            word_count = len(message.split())
            # Normalize between 10-100 words as ideal range
            completeness = min(1.0, max(0, (word_count - 5) / 95))
            completeness_scores.append(completeness)
            
        return sum(completeness_scores) / len(completeness_scores) if completeness_scores else 0.0
    
    def _analyze_sentiment(self, messages: List[Dict[str, str]]) -> str:
        """
        Determine overall user sentiment
        """
        user_messages = [msg['message'] for msg in messages if msg['sender'] == 'user']
        if not user_messages:
            return 'neutral'
            
        # Combine all user messages for analysis
        combined_text = ' '.join(user_messages)
        blob = TextBlob(combined_text)
        # Type ignore to avoid Pyright false positive
        polarity = blob.sentiment.polarity  # type: ignore
        
        text_lower = combined_text.lower()
        positive_matches = sum(1 for keyword in self.positive_keywords if keyword in text_lower)
        negative_matches = sum(1 for keyword in self.negative_keywords if keyword in text_lower)
        
        # Combine TextBlob polarity with keyword matching
        if polarity > 0.1 or positive_matches > negative_matches:
            return 'positive'
        elif polarity < -0.1 or negative_matches > positive_matches:
            return 'negative'
        else:
            return 'neutral'
    
    def _analyze_empathy(self, messages: List[Dict[str, str]]) -> float:
        """
        Analyze empathy in AI responses
        """
        ai_messages = [msg['message'] for msg in messages if msg['sender'] == 'ai']
        if not ai_messages:
            return 0.0
            
        empathy_scores = []
        for message in ai_messages:
            text_lower = message.lower()
            
            empathy_matches = sum(1 for keyword in self.empathy_keywords if keyword in text_lower)
            
            # Normalize empathy score (max 5 empathy keywords for 100% score)
            empathy_score = min(1.0, empathy_matches / 5)
            empathy_scores.append(empathy_score)
            
        return sum(empathy_scores) / len(empathy_scores) if empathy_scores else 0.0
    
    def _analyze_response_time(self, messages: List[Dict[str, str]]) -> float:
        """
        Analyze average response time (mock implementation)
        In a real system, this would use actual timestamps
        """
        # For demo purposes, we'll simulate response times
        # In a real implementation, we would calculate based on actual timestamps
        
        # Simulate response times between 0.5 and 5 seconds
        num_responses = len([msg for msg in messages if msg['sender'] == 'ai'])
        if num_responses == 0:
            return 2.5
            
        total_time = sum(random.uniform(0.5, 5.0) for _ in range(num_responses))
        return round(total_time / num_responses, 1)
    
    def _analyze_resolution(self, messages: List[Dict[str, str]]) -> float:
        """
        Analyze if the conversation resolved the user's issue
        """
        all_messages = ' '.join([msg['message'].lower() for msg in messages])
        
        matches = sum(1 for keyword in self.resolution_keywords if keyword in all_messages)
        
        # Normalize resolution score (max 5 keywords for 100% score)
        return min(1.0, matches / 5)
    
    def _analyze_escalation_need(self, messages: List[Dict[str, str]]) -> bool:
        """
        Determine if the conversation should be escalated
        """
        all_messages = ' '.join([msg['message'].lower() for msg in messages])
        
        matches = sum(1 for keyword in self.escalation_keywords if keyword in all_messages)
        return matches > 2  # Escalate if more than 2 escalation keywords found
    
    def _count_fallbacks(self, messages: List[Dict[str, str]]) -> int:
        """
        Count how many times AI used fallback responses
        """
        ai_messages = [msg['message'].lower() for msg in messages if msg['sender'] == 'ai']
        fallback_count = 0
        
        for message in ai_messages:
            for phrase in self.fallback_phrases:
                if phrase in message:
                    fallback_count += 1
                    break  # Count only once per message
                    
        return fallback_count