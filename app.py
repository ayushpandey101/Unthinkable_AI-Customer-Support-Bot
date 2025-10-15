import sys
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import uuid
from datetime import datetime

from database import Database
from llm.llm_service import LLMService
from config import Config

if sys.version_info >= (3, 13):
    print("⚠️  WARNING: Python 3.13+ detected. Recommended: Python 3.11 or 3.12")
    print("For optimal performance, please use Python 3.11 or 3.12\n")

app = Flask(__name__, static_folder='static')
CORS(app)

db = Database(Config.DATABASE_NAME)
llm_service = LLMService()

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/session/create', methods=['POST'])
def create_session():
    data = request.json or {}
    session_id = str(uuid.uuid4())
    user_info = data.get('user_info', {})
    
    db.create_session(session_id, user_info)
    
    welcome_message = "Hello! I'm your AI support assistant. I can help you with account issues, technical questions, billing, and more. How can I assist you today?"
    db.add_message(session_id, 'assistant', welcome_message)
    
    return jsonify({
        'session_id': session_id,
        'message': welcome_message,
        'timestamp': datetime.now().isoformat()
    }), 201

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    session_id = data.get('session_id')
    user_message = data.get('message')
    
    if not session_id or not user_message:
        return jsonify({'error': 'session_id and message are required'}), 400
    
    session = db.get_session_status(session_id)
    if not session:
        return jsonify({'error': 'Invalid session_id'}), 404
    
    if session['escalated']:
        return jsonify({
            'response': 'This conversation has been escalated to a human agent. Please wait for assistance.',
            'escalated': True
        }), 200
    
    db.add_message(session_id, 'user', user_message)
    history = db.get_conversation_history(session_id, Config.MAX_CONTEXT_MESSAGES)
    ai_result = llm_service.generate_response(user_message, history)
    
    print(f"💬 AI Result: {ai_result}")
    
    db.add_message(
        session_id, 
        'assistant', 
        ai_result['response'],
        metadata={
            'confidence': ai_result.get('confidence', 0),
            'escalation_suggested': ai_result.get('escalate', False),
            'source': ai_result.get('source', 'unknown')
        }
    )
    
    if ai_result.get('escalate'):
        db.escalate_session(session_id, ai_result.get('reason', 'User request'))
        summary = llm_service.summarize_conversation(history)
        
        return jsonify({
            'response': ai_result['response'],
            'escalated': True,
            'escalation_reason': ai_result.get('reason'),
            'conversation_summary': summary
        }), 200
    
    return jsonify({
        'response': ai_result['response'],
        'escalated': False,
        'confidence': ai_result.get('confidence', 0)
    }), 200

@app.route('/api/session/<session_id>/history', methods=['GET'])
def get_history(session_id):
    limit = request.args.get('limit', 50, type=int)
    history = db.get_conversation_history(session_id, limit)
    
    return jsonify({
        'session_id': session_id,
        'messages': history,
        'count': len(history)
    }), 200

@app.route('/api/session/<session_id>/status', methods=['GET'])
def get_session_status(session_id):
    session = db.get_session_status(session_id)
    
    if not session:
        return jsonify({'error': 'Session not found'}), 404
    
    return jsonify(session), 200

@app.route('/api/session/<session_id>/escalate', methods=['POST'])
def manual_escalate(session_id):
    data = request.json or {}
    reason = data.get('reason', 'Manual escalation by user')
    
    db.escalate_session(session_id, reason)
    history = db.get_conversation_history(session_id)
    summary = llm_service.summarize_conversation(history)
    
    return jsonify({
        'session_id': session_id,
        'escalated': True,
        'reason': reason,
        'summary': summary
    }), 200

@app.route('/api/faqs', methods=['GET'])
def get_faqs():
    faqs = llm_service.faqs
    
    return jsonify({
        'faqs': faqs,
        'count': len(faqs),
        'note': 'Bot uses AI to understand and answer questions beyond these FAQs'
    }), 200

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'mode': 'AI-powered (Gemini)' if llm_service.client else 'FAQ-based',
        'ai_available': llm_service.client is not None,
        'ai_model': 'Google Gemini Pro' if llm_service.client else None,
        'faq_count': len(llm_service.faqs)
    }), 200

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get bot statistics"""
    return jsonify({
        'bot_name': 'AI Customer Support Bot',
        'mode': 'AI-powered (Google Gemini)' if llm_service.client else 'Smart FAQ matching',
        'features': [
            'Intelligent response generation',
            'Context-aware conversations',
            'Automatic escalation detection',
            'Session management',
            'Conversation history',
            'Multi-turn dialogue support'
        ],
        'faq_database': f"{len(llm_service.faqs)} questions",
        'ai_model': 'Google Gemini Pro' if llm_service.client else 'Pattern matching',
        'capabilities': [
            'Password reset help',
            'Billing & payment questions',
            'Technical troubleshooting',
            'Feature explanations',
            'Account management',
            'Integration guidance'
        ]
    }), 200

@app.route('/api/test', methods=['POST'])
def test_endpoint():
    data = request.json or {}
    test_message = data.get('message', 'How do I reset my password?')
    
    ai_result = llm_service.generate_response(test_message, [])
    
    return jsonify({
        'test_message': test_message,
        'response': ai_result['response'],
        'confidence': ai_result.get('confidence', 0),
        'escalate': ai_result.get('escalate', False),
        'reason': ai_result.get('reason', ''),
        'ai_active': llm_service.client is not None,
        'ai_model': 'Google Gemini Pro' if llm_service.client else None
    }), 200

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🤖 AI Customer Support Bot Starting...")
    print("="*70)
    print(f"📍 Frontend: http://localhost:5000")
    print(f"📍 API: http://localhost:5000/api")
    print(f"📚 FAQs Loaded: {len(llm_service.faqs)}")
    print(f"🧠 AI Mode: {'Google Gemini Pro' if llm_service.client else 'Smart FAQ Matching'}")
    
    if llm_service.client is None:
        print("\n💡 TIP: Add Gemini API key to .env for full AI capabilities:")
        print("   GEMINI_API_KEY=your-api-key-here")
        print("   Get key from: https://makersuite.google.com/app/apikey")
    
    print("="*70 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)