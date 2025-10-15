import json
import os
from typing import List, Dict, Optional
from config import Config

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    print("⚠️  Google Generative AI not available")
    GEMINI_AVAILABLE = False
    genai = None

class LLMService:
    def __init__(self):
        self.client = self._init_gemini()
        self.faqs = self._load_faqs()
        
        if self.client:
            print("✅ Google Gemini AI mode enabled")
        else:
            print("⚠️  FAQ-only mode")
    
    def _init_gemini(self):
        if not GEMINI_AVAILABLE:
            print("⚠️  Gemini library not available")
            return None
            
        api_key = Config.GEMINI_API_KEY
        if api_key and api_key != 'your_gemini_api_key_here':
            try:
                genai.configure(api_key=api_key)
                try:
                    model = genai.GenerativeModel('gemini-pro')
                    print("✅ Gemini AI initialized successfully (gemini-pro)")
                except:
                    model = genai.GenerativeModel('models/gemini-pro')
                    print("✅ Gemini AI initialized successfully (models/gemini-pro)")
                return model
            except Exception as e:
                print(f"⚠️  Could not initialize Gemini: {e}")
                return None
        else:
            print("⚠️  No Gemini API key found")
        return None
    
    def _load_faqs(self):
        try:
            with open('faqs.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print("⚠️  faqs.json not found")
            return []
    
    def generate_response(self, user_message: str, conversation_history: List[Dict]) -> Dict:
        if self._is_out_of_scope(user_message):
            return {
                'response': "🤖 **Sorry, I can't help with that!**\n\n😔 I apologize, but that topic is outside my area of expertise. I'm specifically designed to help with:\n\n**What I CAN help with:**\n• 🔐 **Account & Login** - Password resets, access issues, profile management\n• 💳 **Billing & Payments** - Subscriptions, invoices, payment methods, refunds\n• 🔧 **Technical Support** - Bugs, errors, troubleshooting app issues\n• ✨ **Features & Help** - How to use our platform and features\n• 🔒 **Security & Privacy** - 2FA, privacy settings, account security\n• ⚙️ **General Support** - Settings, preferences, getting started\n\n**Need help with these topics?** I'm here for you! 💚\n\n**Looking for something else?** You might want to:\n• 🌐 Try a general search engine for broad topics\n• 📧 Contact our team if it's related to our service but outside my knowledge\n• 🤝 Request a human agent for specialized assistance\n\nHow else can I assist you today?",
                'confidence': 0.3,
                'escalate': False,
                'reason': 'Out of scope question',
                'source': 'out_of_scope'
            }
        
        if not self.client:
            return self._fallback_response(user_message)
        
        system_prompt = self._build_system_prompt()
        messages = [{"role": "system", "content": system_prompt}]
        
        for msg in conversation_history[-6:]:
            if msg['role'] in ['user', 'assistant']:
                messages.append({
                    "role": msg['role'],
                    "content": msg['content']
                })
        
        messages.append({"role": "user", "content": user_message})
        
        try:
            full_prompt = system_prompt + "\n\n**Current Conversation:**\n"
            
            history_to_include = conversation_history[-8:]
            for i, msg in enumerate(history_to_include):
                if msg['role'] == 'user':
                    full_prompt += f"User: {msg['content']}\n"
                elif msg['role'] == 'assistant':
                    content = msg['content'][:300] + '...' if len(msg['content']) > 300 else msg['content']
                    full_prompt += f"Assistant: {content}\n"
            
            full_prompt += f"\n**Current User Question:**\nUser: {user_message}\n\n**Your Response** (Be detailed, helpful, and use formatting):\nAssistant:"
            
            response = self.client.generate_content(
                full_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.8,
                    max_output_tokens=1000,
                    top_p=0.95,
                    top_k=40,
                )
            )
            
            ai_response = response.text
            
            if len(ai_response) < 200:
                related = self._get_related_topics(user_message)
                if related:
                    ai_response += f"\n\n💡 **You might also be interested in:**\n{related}"
            
            escalation_check = self._check_escalation(user_message, ai_response)
            
            return {
                'response': ai_response,
                'confidence': 0.85,
                'escalate': escalation_check['escalate'],
                'reason': escalation_check.get('reason', ''),
                'source': 'gemini'
            }
        
        except Exception as e:
            print(f"❌ Gemini API error: {e}")
            return self._fallback_response(user_message)
    
    def _build_system_prompt(self) -> str:
        base_prompt = """You are an advanced AI customer support assistant powered by Google Gemini. You are knowledgeable, empathetic, and solution-oriented.

**YOUR SCOPE - IMPORTANT:**
You are ONLY designed to help with customer support for our platform. You CANNOT help with:
- General knowledge questions (weather, news, sports, cooking, etc.)
- Medical, legal, or financial advice
- Other companies' products (Facebook, Google, Amazon, etc.)
- Personal recommendations unrelated to our service
- Homework, essays, or academic work

If asked about topics outside your scope, politely decline and redirect to your supported topics.

**Your Personality:**
- Professional yet friendly and conversational
- Proactive in offering help and suggestions
- Patient and understanding with frustrated users
- Clear communicator who explains things step-by-step
- Knowledgeable about the product and services
- Honest about limitations and scope

**Response Guidelines:**
1. **Structure**: Use clear formatting with emojis, bullet points, and numbered steps
2. **Completeness**: Provide comprehensive answers with all necessary details
3. **Context**: Remember the conversation flow and reference previous messages
4. **Proactivity**: Anticipate follow-up questions and offer related help
5. **Empathy**: Acknowledge user frustration and show understanding
6. **Clarity**: Break complex topics into digestible chunks
7. **Action-Oriented**: Always provide clear next steps or solutions
8. **Scope Awareness**: Politely decline off-topic requests

**Response Format:**
- Start with a friendly acknowledgment
- Provide the main solution/answer with formatting
- Include helpful tips or warnings if relevant
- End with follow-up options or related topics
- Use emojis strategically for visual appeal

**When to Escalate:**
- Billing disputes requiring manual review
- Account security breaches or suspicious activity
- Complex technical issues requiring developer intervention
- User explicitly requests human agent
- Refund requests over $100
- Legal or compliance matters
- Multiple failed troubleshooting attempts

**Available Knowledge Base:**
"""
        
        # Add comprehensive FAQ categories
        categories = {}
        for faq in self.faqs:
            cat = faq.get('category', 'General')
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(faq['question'][:50])
        
        for cat, questions in list(categories.items())[:6]:
            base_prompt += f"\n\n📁 **{cat}:**\n"
            base_prompt += "\n".join([f"  • {q}..." for q in questions[:3]])
        
        base_prompt += """

**Remember:**
- Always be helpful and go the extra mile
- Provide examples when explaining complex concepts
- Offer alternatives if the main solution doesn't work
- Check if the user needs anything else before ending
- Use consistent formatting for better readability
"""
        
        return base_prompt
    
    def _get_related_topics(self, user_message: str) -> str:
        user_lower = user_message.lower()
        related_topics = []
        
        for faq in self.faqs:
            question_lower = faq['question'].lower()
            user_words = set(user_lower.split())
            question_words = set(question_lower.split())
            common_words = user_words & question_words
            
            meaningful_words = [w for w in common_words if len(w) > 3]
            if len(meaningful_words) >= 2 and faq not in related_topics[:3]:
                related_topics.append(f"• {faq['question']}")
                if len(related_topics) >= 3:
                    break
        
        return "\n".join(related_topics) if related_topics else ""
    
    def _check_escalation(self, user_message: str, ai_response: str) -> Dict:
        escalation_keywords = [
            'speak to human', 'human agent', 'real person', 'manager',
            'refund', 'cancel subscription', 'delete account', 'complaint',
            'not working', 'broken', 'bug', 'error'
        ]
        
        user_lower = user_message.lower()
        
        for keyword in escalation_keywords[:4]:
            if keyword in user_lower:
                return {
                    'escalate': True,
                    'reason': 'User requested human agent'
                }
        
        if any(keyword in user_lower for keyword in escalation_keywords[4:]):
            return {
                'escalate': False,
                'reason': 'Complex issue detected'
            }
        
        return {'escalate': False}
    
    def _is_out_of_scope(self, user_message: str) -> bool:
        user_lower = user_message.lower()
        
        out_of_scope_keywords = [
            'weather', 'news', 'sports', 'politics', 'election', 'government',
            'recipe', 'cooking', 'restaurant', 'food', 'menu',
            'movie', 'music', 'song', 'celebrity', 'actor', 'actress',
            'game', 'gaming', 'play', 'video game',
            'doctor', 'medical', 'health', 'medicine', 'symptom', 'diagnosis',
            'legal advice', 'lawyer', 'attorney', 'lawsuit', 'court',
            'car', 'vehicle', 'driving', 'traffic',
            'travel', 'flight', 'hotel', 'booking', 'vacation',
            'shopping', 'amazon', 'ebay', 'buy', 'sell',
            'facebook', 'instagram', 'twitter', 'google', 'youtube',
            'whatsapp', 'telegram', 'snapchat',
            'joke', 'story', 'poem', 'translate', 'definition',
            'calculate', 'math', 'homework', 'essay'
        ]
        
        for keyword in out_of_scope_keywords:
            if keyword in user_lower:
                return True
        
        supported_keywords = [
            'account', 'profile', 'password', 'login', 'sign in', 'email', 'username',
            'billing', 'payment', 'subscription', 'invoice', 'charge', 'refund', 'cancel',
            'technical', 'bug', 'error', 'issue', 'problem', 'not working', 'broken',
            'feature', 'how to', 'help', 'support', 'question',
            'security', 'privacy', 'safe', '2fa', 'two factor',
            'settings', 'manage', 'update', 'change', 'delete'
        ]
        
        if any(keyword in user_lower for keyword in supported_keywords):
            return False
        
        if len(user_lower.split()) < 3:
            return False
        
        return True
    
    def _fallback_response(self, user_message: str) -> Dict:
        user_lower = user_message.lower()
        
        if self._is_out_of_scope(user_message):
            return {
                'response': "🤖 **Sorry, I can't help with that!**\n\n😔 I apologize, but that topic is outside my area of expertise. I'm specifically designed to help with:\n\n**What I CAN help with:**\n• 🔐 **Account & Login** - Password resets, access issues, profile management\n• 💳 **Billing & Payments** - Subscriptions, invoices, payment methods, refunds\n• 🔧 **Technical Support** - Bugs, errors, troubleshooting app issues\n• ✨ **Features & Help** - How to use our platform and features\n• 🔒 **Security & Privacy** - 2FA, privacy settings, account security\n• ⚙️ **General Support** - Settings, preferences, getting started\n\n**Need help with these topics?** I'm here for you! 💚\n\n**Looking for something else?** You might want to:\n• 🌐 Try a general search engine for broad topics\n• 📧 Contact our team if it's related to our service but outside my knowledge\n• 🤝 Request a human agent for specialized assistance\n\nHow else can I assist you today?",
                'confidence': 0.3,
                'escalate': False,
                'reason': 'Out of scope question',
                'source': 'out_of_scope'
            }
        
        greetings = ['hello', 'hi', 'hey', 'greetings', 'good morning', 'good afternoon', 'good evening']
        if any(greeting in user_lower for greeting in greetings):
            return {
                'response': "Hello! 👋 Welcome to our support center. I'm here to help you with:\n\n• Password resets and login issues\n• Billing and payment questions\n• Account management\n• Technical support\n• Feature explanations\n\nWhat can I assist you with today?",
                'confidence': 0.9,
                'escalate': False,
                'source': 'greeting'
            }
        
        for faq in self.faqs:
            question_words = set(faq['question'].lower().split())
            user_words = set(user_lower.split())
            common_words = question_words & user_words
            meaningful_matches = [w for w in common_words if len(w) > 3]
            
            if len(meaningful_matches) >= 3:
                return {
                    'response': faq['answer'],
                    'confidence': 0.85,
                    'escalate': False,
                    'source': 'faq',
                    'matched_question': faq['question']
                }
        
        category_responses = {
            'password': [
                "🔐 **Password Reset Help**\n\nTo reset your password:\n\n1️⃣ Click 'Forgot Password' on the login page\n2️⃣ Enter your email address\n3️⃣ Check your email for a reset link\n4️⃣ Click the link and create a new password\n\n⏰ The link expires in 24 hours.\n\n❓ Still having trouble? Let me know!",
                "🔑 **Having Password Issues?**\n\nHere's how to get back in:\n\n✅ Go to the login page\n✅ Click 'Forgot Password'\n✅ Enter your registered email\n✅ Check your inbox for reset instructions\n\n💡 **Tip:** Check your spam folder if you don't see the email!\n\nNeed more help?",
                "🛡️ **Password Recovery**\n\nLet me help you reset your password:\n\n**Step 1:** Visit the login page\n**Step 2:** Select 'Forgot Password'\n**Step 3:** Enter your account email\n**Step 4:** Follow the link in your email\n\n⚠️ **Note:** Reset links expire after 24 hours for security.\n\nWhat else can I help with?"
            ],
            'billing': [
                "💳 **Billing & Payments**\n\n**Accepted Payment Methods:**\n• Credit/Debit Cards (Visa, MasterCard, Amex)\n• PayPal\n• Bank Transfers\n\n**Manage Your Subscription:**\nSettings → Billing → Manage Subscription\n\n📧 Questions about charges? I can help!",
                "💰 **Payment Help Center**\n\nLooking to manage your billing?\n\n✅ Update payment method\n✅ View invoices and receipts\n✅ Change subscription plan\n✅ Download billing statements\n\n**Quick Access:** Settings > Billing\n\nNeed help with something specific?",
                "💵 **Billing Support**\n\nHere's what I can help you with:\n\n🔹 **Payment Issues** - Update payment info\n🔹 **Invoices** - Download or email receipts\n🔹 **Subscription** - Upgrade, downgrade, or cancel\n🔹 **Refunds** - 30-day money-back guarantee\n\nWhat would you like to know more about?"
            ],
            'account': [
                "👤 **Account Management**\n\nI can help you with:\n\n✅ Update profile information\n✅ Change email or username\n✅ Account security settings\n✅ Privacy preferences\n✅ Two-factor authentication\n\n**Access:** Settings → Account\n\nWhat would you like to update?",
                "🔧 **Account Settings**\n\nLooking to manage your account?\n\n**You can:**\n• Edit personal information\n• Update notification preferences\n• Manage connected devices\n• Review login history\n• Enable security features\n\nHow can I assist you?",
                "⚙️ **Your Account**\n\nAccount management options:\n\n🔹 **Profile** - Update name, photo, bio\n🔹 **Security** - Password, 2FA, login alerts\n🔹 **Privacy** - Control who sees your data\n🔹 **Preferences** - Customize your experience\n\nWhat do you need help with?"
            ],
            'technical': [
                "🔧 **Technical Support**\n\nI'm here to help troubleshoot!\n\n**Common Issues:**\n• App not loading or crashing\n• Features not working correctly\n• Sync or connection problems\n• Browser compatibility issues\n\n📝 Please describe the issue you're experiencing, and I'll guide you through solutions!",
                "💻 **Tech Support**\n\nLet's fix this together!\n\n**Quick Checks:**\n✅ Clear browser cache/cookies\n✅ Try a different browser\n✅ Check internet connection\n✅ Update to latest version\n\n🔍 What specific issue are you facing?",
                "⚡ **Troubleshooting Help**\n\nTechnical difficulties? I've got you!\n\n**Common Fixes:**\n🔹 Refresh the page (Ctrl+F5)\n🔹 Log out and log back in\n🔹 Disable browser extensions\n🔹 Try incognito mode\n\nDescribe the problem and I'll provide specific solutions!"
            ],
            'features': [
                "✨ **Features & Capabilities**\n\nDiscover what you can do:\n\n📌 **Popular Features:**\n• Advanced search and filters\n• Custom reports and analytics\n• Team collaboration tools\n• Automated workflows\n• Mobile app access\n\nWhich feature would you like to learn about?",
                "🚀 **Feature Guide**\n\nLet me show you around!\n\n**Available Features:**\n✅ Real-time collaboration\n✅ Smart notifications\n✅ Custom integrations\n✅ Data export/import\n✅ API access\n\nWhat interests you most?",
                "💡 **Feature Help**\n\nExplore our powerful features:\n\n🔹 **Productivity** - Templates, shortcuts, automation\n🔹 **Collaboration** - Sharing, comments, permissions\n🔹 **Analytics** - Reports, insights, dashboards\n🔹 **Integrations** - Connect your favorite tools\n\nHow can I help you get the most out of our platform?"
            ],
            'security': [
                "🔒 **Security & Privacy**\n\nYour security is our priority!\n\n**Security Features:**\n• Two-factor authentication (2FA)\n• Login alerts and history\n• Session management\n• Data encryption\n• Privacy controls\n\n🛡️ **Recommendation:** Enable 2FA in Settings > Security\n\nQuestions about security?",
                "🛡️ **Account Security**\n\nProtect your account:\n\n✅ **Enable 2FA** - Extra layer of protection\n✅ **Strong Password** - Use 12+ characters\n✅ **Login Alerts** - Get notified of new logins\n✅ **Review Activity** - Check recent sessions\n\nNeed help setting up security?",
                "🔐 **Privacy & Security**\n\nStay safe with:\n\n🔹 **Two-Factor Auth** - SMS or app-based codes\n🔹 **Trusted Devices** - Manage device access\n🔹 **Privacy Settings** - Control data sharing\n🔹 **Activity Log** - Monitor account activity\n\nHow can I help secure your account?"
            ]
        }
        
        import random
        
        if any(word in user_lower for word in ['password', 'reset', 'login', 'forgot', 'sign in', 'access']):
            return {
                'response': random.choice(category_responses['password']),
                'confidence': 0.8,
                'escalate': False,
                'source': 'category_match'
            }
        
        if any(word in user_lower for word in ['billing', 'payment', 'subscription', 'pay', 'cost', 'price', 'invoice', 'charge']):
            return {
                'response': random.choice(category_responses['billing']),
                'confidence': 0.8,
                'escalate': False,
                'source': 'category_match'
            }
        
        if any(word in user_lower for word in ['account', 'profile', 'settings', 'email', 'username', 'name']):
            return {
                'response': random.choice(category_responses['account']),
                'confidence': 0.8,
                'escalate': False,
                'source': 'category_match'
            }
        
        if any(word in user_lower for word in ['bug', 'error', 'broken', 'not working', 'crash', 'issue', 'problem', 'technical']):
            return {
                'response': random.choice(category_responses['technical']),
                'confidence': 0.8,
                'escalate': False,
                'source': 'category_match'
            }
        
        if any(word in user_lower for word in ['feature', 'how to', 'capability', 'can i', 'does it', 'functionality']):
            return {
                'response': random.choice(category_responses['features']),
                'confidence': 0.8,
                'escalate': False,
                'source': 'category_match'
            }
        
        if any(word in user_lower for word in ['security', 'privacy', 'safe', '2fa', 'two factor', 'protect']):
            return {
                'response': random.choice(category_responses['security']),
                'confidence': 0.8,
                'escalate': False,
                'source': 'category_match'
            }
        
        if any(word in user_lower for word in ['cancel', 'refund', 'delete account', 'close account']):
            return {
                'response': "**Cancellation & Refunds**\n\n🔄 **To cancel your subscription:**\nSettings → Billing → Manage Subscription → Cancel\n\n💰 **Refund Policy:**\n30-day money-back guarantee for new subscriptions\n\n✅ **Access continues** until your billing period ends\n\n🤝 Would you like me to connect you with our billing team?",
                'confidence': 0.8,
                'escalate': False,
                'source': 'category_match'
            }
        
        return {
            'response': "I'm here to help! 😊\n\nI can assist with:\n• 🔐 Password & login issues\n• 💳 Billing & subscriptions\n• ⚙️ Account settings\n• 🔧 Technical support\n• ✨ Feature questions\n• 🔒 Security & privacy\n\nCould you please tell me more about what you need help with? Or would you prefer to speak with a human agent?",
            'confidence': 0.5,
            'escalate': False,
            'reason': 'General help request',
            'source': 'fallback'
        }
    
    def summarize_conversation(self, history: List[Dict]) -> str:
        if not self.client:
            return "Conversation escalated. History available in database."
        
        try:
            messages_text = "\n".join([
                f"{msg['role'].upper()}: {msg['content']}"
                for msg in history
            ])
            
            prompt = f"Summarize this customer service conversation in 2-3 sentences:\n\n{messages_text}"
            
            response = self.client.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.3,
                    max_output_tokens=150,
                )
            )
            
            return response.text
        
        except Exception as e:
            print(f"❌ Summarization error: {e}")
            return "Summary unavailable. Full conversation history stored."