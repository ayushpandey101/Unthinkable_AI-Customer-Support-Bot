# 🤖 AI Customer Support Chatbot

> **A modern, intelligent customer support chatbot powered by Google Gemini AI**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![AI](https://img.shields.io/badge/AI-Google%20Gemini-orange.svg)](https://ai.google.dev/)
[![GitHub](https://img.shields.io/badge/GitHub-Repo-black.svg)](https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot)

---

> 💡 **"The future of customer support is here - intelligent, instant, and available 24/7."**

> ⚡ **This chatbot leverages Google's cutting-edge Gemini AI to provide human-like support with 89+ pre-trained responses and smart context awareness.**

---

## 📋 Table of Contents

- [Features](#-features)
- [Live Demo & Examples](#-live-demo--examples)
- [Installation Guide](#-installation-guide)
- [Quick Start](#-quick-start)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [API Endpoints](#-api-endpoints)
- [Customization](#-customization)
- [Troubleshooting](#-troubleshooting)

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🤖 **Intelligent AI**
- Powered by **Google Gemini AI**
- Context-aware conversations
- Smart fallback system
- Out-of-scope detection

### 💬 **Rich Interface**
- Modern, responsive design
- Light/Dark mode toggle
- Typing indicators
- Confidence scoring

</td>
<td width="50%">

### 📚 **Comprehensive Support**
- **89 FAQ entries** organized
- 12 topic categories
- Natural language matching
- Multi-turn dialogues

### 🔐 **Enterprise Features**
- Session management
- Conversation history
- Auto-escalation
- SQLite database

</td>
</tr>
</table>

---

## 🎬 Live Demo & Examples

### 🌐 Website Interface

> **Clean, modern interface with light/dark mode support**

The chatbot features a **floating widget** that can be minimized or expanded:

```
┌─────────────────────────────────────┐
│  🤖 AI Support Assistant            │
│  ● Online • Powered by Gemini AI    │
├─────────────────────────────────────┤
│                                     │
│  👤 User: How do I reset password?  │
│                                     │
│  🤖 Bot: 🔐 Password Reset Help     │
│         To reset your password:     │
│         1️⃣ Click 'Forgot Password'  │
│         2️⃣ Enter your email         │
│         3️⃣ Check your inbox         │
│         4️⃣ Create new password      │
│                                     │
│         ⏰ Link expires in 24hrs    │
│                                     │
│  [Type your message...]      [Send] │
└─────────────────────────────────────┘
```

### 💬 Example Conversations

<details>
<summary><b>Example 1: Password Reset</b> (Click to expand)</summary>

**User:** "I forgot my password"

**Bot:** 
```
🔐 Password Reset Help

To reset your password:

1️⃣ Click 'Forgot Password' on the login page
2️⃣ Enter your email address
3️⃣ Check your email for a reset link
4️⃣ Click the link and create a new password

⏰ The link expires in 24 hours.

❓ Still having trouble? Let me know!
```

</details>

<details>
<summary><b>Example 2: Billing Question</b> (Click to expand)</summary>

**User:** "How do I update my payment method?"

**Bot:**
```
� Billing & Payments

To update your payment method:

**Steps:**
1️⃣ Go to Settings → Billing
2️⃣ Click "Manage Payment Methods"
3️⃣ Add new card or edit existing
4️⃣ Save changes

**Accepted Methods:**
• Credit/Debit Cards (Visa, MasterCard, Amex)
• PayPal
• Bank Transfers

📧 Questions about charges? I can help!
```

</details>

<details>
<summary><b>Example 3: Out-of-Scope Detection</b> (Click to expand)</summary>

**User:** "What's the weather today?"

**Bot:**
```
🤖 Sorry, I can't help with that!

😔 That topic is outside my area of expertise.

**What I CAN help with:**
• 🔐 Account & Login - Password resets, access issues
• 💳 Billing & Payments - Subscriptions, invoices
• 🔧 Technical Support - Bugs, troubleshooting
• ✨ Features & Help - Platform usage
• 🔒 Security & Privacy - 2FA, account security

Looking for something else? Try a general search engine
or request a human agent! 💚
```

</details>

### ✨ Key Features in Action

| Feature | Description | Visual |
|---------|-------------|--------|
| **Typing Indicator** | Shows "🤔 Thinking..." while AI processes | `●●●` Animation |
| **Confidence Score** | Displays AI confidence (e.g., "🧠 85%") | Badge on responses |
| **Quick Actions** | Pre-made buttons like "Reset Password" | Button row |
| **Dark Mode** | 🌙 Toggle between light/dark themes | Theme button |
| **FAQ Navigation** | Interactive category menu with breadcrumbs | Hierarchical menu |
| **Session History** | Remembers context across messages | Persistent chat |

> 💡 **Pro Tip:** The chatbot gets smarter with each interaction, learning from conversation context!

---

## 📦 Installation Guide

> 🎯 **Follow these steps carefully to set up your chatbot in under 5 minutes!**

### Prerequisites

Before you begin, ensure you have:

- ✅ **Python 3.11+** installed ([Download here](https://www.python.org/downloads/))
- ✅ **Git** installed ([Download here](https://git-scm.com/downloads))
- ✅ **Google Gemini API Key** ([Get free key](https://makersuite.google.com/app/apikey))
- ✅ **Code Editor** (VS Code, PyCharm, or similar)

> ⚠️ **Note:** Python 3.12 is recommended for best compatibility. Python 3.13+ may show warnings.

---

### 🔧 Step-by-Step Installation

#### **Step 1: Clone the Repository**

Open your terminal/command prompt and run:

```bash
# Clone the repository
git clone https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot.git

# Navigate to the project directory
cd Unthinkable_AI-Customer-Support-Bot
```

> 💡 **Tip:** Make sure you're in the correct directory by running `ls` (Mac/Linux) or `dir` (Windows).

---

#### **Step 2: Create Virtual Environment** (Recommended)

> 🛡️ **Why?** Virtual environments keep your project dependencies isolated and clean.

**On Windows:**
```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt when activated.

---

#### **Step 3: Install Dependencies**

```bash
# Upgrade pip first
pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

> ⏱️ **This will install:**
> - Flask 3.0.0 (Web framework)
> - google-generativeai (Gemini AI SDK)
> - flask-cors (Cross-origin requests)
> - python-dotenv (Environment variables)

---

#### **Step 4: Configure Environment Variables**

**Option A: Using the template (Recommended)**
```bash
# Copy the example file
cp .env.example .env

# On Windows use:
copy .env.example .env
```

**Option B: Create manually**
```bash
# Create new .env file
touch .env  # On Windows: type nul > .env
```

**Then edit `.env` with your API key:**
```env
# Required: Your Gemini API Key
GEMINI_API_KEY=AIzaSy...your-actual-key-here

# Optional: Application Settings
FLASK_ENV=development
FLASK_DEBUG=true
```

> 🔑 **Get your API key:**
> 1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
> 2. Sign in with Google account
> 3. Click "Create API Key"
> 4. Copy and paste into `.env` file

---

#### **Step 5: Run the Application**

```bash
# Start the Flask server
python app.py
```

**Expected Output:**
```
✅ Gemini AI initialized successfully (gemini-pro)
✅ Google Gemini AI mode enabled

======================================================================
🤖 AI Customer Support Bot Starting...
======================================================================
📍 Frontend: http://localhost:5000
📍 API: http://localhost:5000/api
📚 FAQs Loaded: 89
🧠 AI Mode: Google Gemini Pro
======================================================================

 * Running on http://127.0.0.1:5000
```

---

#### **Step 6: Access the Chatbot**

Open your web browser and visit:

🌐 **http://localhost:5000**

You should see:
- ✅ A clean landing page with "Try AI Assistant" button
- ✅ Floating chat widget in the bottom-right corner
- ✅ Click the widget to start chatting!

---

### 🎉 Success! You're All Set!

> **"Congratulations! Your AI chatbot is now live and ready to assist."** 🚀

Try asking questions like:
- "How do I reset my password?"
- "Tell me about billing"
- "I need technical support"

---

## 🚀 Quick Start

> **Already familiar with Python and Flask? Here's the express version:**

```bash
# Clone
git clone https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot.git
cd Unthinkable_AI-Customer-Support-Bot

# Setup
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# Run
python app.py

# Visit
# http://localhost:5000
```

✅ **Done in 2 minutes!**

---

## 🛠️ Tech Stack

<table>
<tr>
<td align="center" width="25%">
<img src="https://img.icons8.com/color/96/000000/python.png" width="48"><br>
<b>Python 3.11+</b><br>
Core Backend
</td>
<td align="center" width="25%">
<img src="https://img.icons8.com/ios/50/000000/flask.png" width="48"><br>
<b>Flask 3.0.0</b><br>
Web Framework
</td>
<td align="center" width="25%">
<img src="https://img.icons8.com/color/96/000000/google-logo.png" width="48"><br>
<b>Gemini AI</b><br>
AI Engine
</td>
<td align="center" width="25%">
<img src="https://img.icons8.com/ios/50/000000/database.png" width="48"><br>
<b>SQLite</b><br>
Database
</td>
</tr>
</table>

### Dependencies

```txt
Flask==3.0.0
flask-cors==4.0.0
google-generativeai==0.3.1
python-dotenv==1.0.0
```

---

## 📁 Project Structure

```
customer-support-bot/
│
├── 📄 app.py                      # Flask application & API routes
├── 📄 config.py                   # Configuration settings
├── 📄 database.py                 # SQLite database manager
├── 📄 faqs.json                   # 89 FAQ entries with rich formatting
├── 📄 requirements.txt            # Python dependencies
├── 📄 .env.example                # Environment template
│
├── 📂 llm/
│   ├── __init__.py
│   └── llm_service.py            # Gemini AI service & smart fallbacks
│
└── 📂 static/
    ├── index.html                # Chat interface
    ├── styles.css                # Modern styling with animations
    └── script.js                 # Frontend logic & FAQ navigation
```

---

## 🔌 API Endpoints

### Session Management

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/session/create` | POST | Create new chat session |
| `/api/session/<id>/status` | GET | Get session information |
| `/api/session/<id>/history` | GET | Get conversation history |
| `/api/session/<id>/escalate` | POST | Manually escalate to human |

### Chat Operations

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/chat` | POST | Send message and get AI response |
| `/api/faqs` | GET | Get all FAQ entries |
| `/api/health` | GET | Health check & system status |
| `/api/test` | POST | Test endpoint for debugging |

### Example Request

```bash
# Create session
curl -X POST http://localhost:5000/api/session/create \
  -H "Content-Type: application/json" \
  -d '{"user_info": {"browser": "Chrome"}}'

# Send message
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "your-session-id",
    "message": "How do I reset my password?"
  }'
```

### Example Response

```json
{
  "response": "🔐 **Password Reset Help**\n\nTo reset your password:\n\n1️⃣ Click 'Forgot Password' on the login page...",
  "confidence": 0.85,
  "escalated": false,
  "source": "gemini"
}
```

---

## 🎨 Customization

### 1. Update FAQ Database

Edit `faqs.json` to add/modify support topics:

```json
{
  "id": 90,
  "category": "Account",
  "question": "How do I change my email?",
  "answer": "To change your email:\n\n1️⃣ Go to Settings...\n2️⃣ Click Account..."
}
```

### 2. Customize AI Behavior

Edit `llm/llm_service.py` (line 90-95):

```python
generation_config=genai.types.GenerationConfig(
    temperature=0.8,        # 0-1: Higher = more creative
    max_output_tokens=1000, # Max response length
    top_p=0.95,
    top_k=40,
)
```

### 3. Change Color Theme

Edit `static/styles.css`:

```css
:root {
    --primary-color: #0d9488;      /* Teal - change to your brand */
    --secondary-color: #14b8a6;    /* Cyan */
    --user-color: #3b82f6;         /* Blue - user messages */
}
```

### 4. Modify System Prompt

Edit the `_build_system_prompt()` method in `llm/llm_service.py` to change AI personality and behavior.

---

## 🐛 Troubleshooting

> **"Encountering issues? Don't worry - most problems have quick fixes!"**

### ❌ Issue: Gemini API Error (404)

**Symptom:** 
```
❌ Gemini API error: 404 models/gemini-pro is not found
```

**Solutions:**

<details>
<summary><b>Solution 1: Verify API Key</b></summary>

```bash
# Check your .env file
cat .env  # On Windows: type .env

# Make sure it looks like:
GEMINI_API_KEY=AIzaSy...real-key-here
```

Test your API key at [Google AI Studio](https://makersuite.google.com/)

</details>

<details>
<summary><b>Solution 2: Update Model Name</b></summary>

Edit `llm/llm_service.py` line 28:

```python
# Try these alternatives:
model = genai.GenerativeModel('gemini-1.5-flash')  # Faster
# OR
model = genai.GenerativeModel('gemini-1.5-pro')    # More accurate
```

</details>

<details>
<summary><b>Solution 3: Check API Access</b></summary>

1. Visit [Google AI Studio](https://makersuite.google.com/)
2. Ensure "Gemini API" is enabled
3. Check rate limits (free tier: 60 requests/minute)

</details>

---

### ❌ Issue: FAQs Not Loading

**Symptom:** 
```
⚠️ faqs.json not found
```

**Solutions:**

- ✅ **Check file exists:** `ls faqs.json` (Windows: `dir faqs.json`)
- ✅ **Validate JSON:** Use [JSONLint](https://jsonlint.com/)
- ✅ **Check encoding:** File must be UTF-8 for emoji support
- ✅ **Restart server:** `Ctrl+C` then `python app.py`

> 💡 **Quick Test:** Run `python -c "import json; print(len(json.load(open('faqs.json'))))"`  
> Should output: `89`

---

### ❌ Issue: Port Already in Use

**Symptom:** 
```
OSError: [Errno 48] Address already in use: 5000
```

**Solution 1: Change Port**

Edit `app.py` (last line):
```python
app.run(host='0.0.0.0', port=5001, debug=True)  # Use port 5001
```

**Solution 2: Kill Existing Process**

**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F
```

**macOS/Linux:**
```bash
lsof -i :5000
kill -9 <PID_NUMBER>
```

---

### ❌ Issue: Python Version Warning

**Symptom:** 
```
⚠️ WARNING: Python 3.13+ detected
```

**Recommendation:** 

> **"Python 3.11 or 3.12 recommended for best compatibility"**

Check your version:
```bash
python --version
```

**To switch Python versions:**

**Windows (using py launcher):**
```bash
py -3.12 -m venv venv
```

**macOS/Linux (using pyenv):**
```bash
pyenv install 3.12.0
pyenv local 3.12.0
```

---

### ❌ Issue: Module Not Found

**Symptom:** 
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**

```bash
# Make sure virtual environment is activated
# You should see (venv) in your terminal

# Reinstall dependencies
pip install -r requirements.txt

# If still not working, try:
pip install --upgrade --force-reinstall -r requirements.txt
```

---

### ❌ Issue: Database Locked

**Symptom:** 
```
sqlite3.OperationalError: database is locked
```

**Solution:**

```bash
# Delete and recreate database
rm customer_support.db  # Windows: del customer_support.db

# Restart the application
python app.py
```

The database will be automatically recreated.

---

### ❌ Issue: CORS Error in Browser

**Symptom:** 
```
Access to fetch at 'http://localhost:5000' has been blocked by CORS policy
```

**Solution:**

Already fixed! Flask-CORS is configured. If you still see this:

1. **Clear browser cache:** `Ctrl+Shift+Delete`
2. **Try incognito/private mode**
3. **Check `app.py` has:** `CORS(app)`

---

### 🆘 Still Having Issues?

> **"Can't find your problem here? We're here to help!"**

1. 📧 **Open an issue:** [GitHub Issues](https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot/issues)
2. 💬 **Check existing issues:** Someone might have solved it
3. 📚 **Read the logs:** Error messages usually point to the solution
4. 🔍 **Enable debug mode:** Set `FLASK_DEBUG=true` in `.env`

**When reporting issues, include:**
- Python version (`python --version`)
- Error message (full traceback)
- Operating system
- Steps to reproduce

---

---

## 💡 Key Concepts

### Smart Response System

The chatbot uses a **multi-tier response strategy**:

1. **🧠 Gemini AI** - Primary intelligent responses with context awareness
2. **🎯 Category Detection** - Detects topic with 3 response variants each
3. **📚 FAQ Matching** - Smart keyword matching against 89 FAQ entries
4. **🔄 Generic Fallback** - Helpful default response if no match found

### Out-of-Scope Detection

The bot **politely declines** questions about:
- ❌ General knowledge (weather, news, sports)
- ❌ Other companies' products
- ❌ Medical/legal advice
- ❌ Personal recommendations unrelated to service

### Category Navigation

Users can browse FAQs through an **interactive hierarchical menu**:
- **6 Main Categories:** Password & Login, Billing, Technical, Features, Security, General
- **Drill-down navigation** to specific topics
- **Breadcrumb tracking** and back buttons
- **Formatted answers** with emojis and step-by-step instructions

---

## 📊 Features at a Glance

| Feature | Description | Status |
|---------|-------------|--------|
| **AI Responses** | Google Gemini-powered intelligent answers | ✅ Active |
| **89 FAQs** | Comprehensive knowledge base | ✅ Active |
| **Session Management** | Track conversations with unique IDs | ✅ Active |
| **Dark Mode** | Toggle between light/dark themes | ✅ Active |
| **Auto-Escalation** | Smart detection for human handoff | ✅ Active |
| **Confidence Scoring** | Shows AI response confidence % | ✅ Active |
| **Mobile Responsive** | Works on all device sizes | ✅ Active |
| **Typing Indicators** | Shows "bot is thinking" animation | ✅ Active |
| **Context Retention** | Remembers conversation history | ✅ Active |
| **Multi-language** | English (extensible to others) | 🟡 Planned |

---

## 🔒 Security & Privacy

- 🔐 **Secure Sessions:** UUID-based session identification
- 💾 **Local Database:** All data stored locally in SQLite
- 🛡️ **No Data Sharing:** Conversations not shared with third parties
- 🔑 **API Key Protection:** Environment variables keep keys secure
- ✅ **CORS Enabled:** Controlled cross-origin requests

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

- 🐛 Report bugs
- 💡 Suggest new features
- 📝 Improve documentation
- 🔧 Submit pull requests

---

## 📄 License

This project is open source and available under the **MIT License**.

---

## 🎯 Roadmap

- [ ] Multi-language support (Spanish, French, German)
- [ ] Voice input/output
- [ ] Advanced analytics dashboard
- [ ] WhatsApp/Telegram integration
- [ ] Custom training on company data
- [ ] Sentiment analysis
- [ ] File attachment support

---

## 📞 Support & Community

> **"Join our community and get help from fellow developers!"**

Need help? Have questions? We're here to assist!

### 🆘 Get Help

| Channel | Purpose | Response Time |
|---------|---------|---------------|
| � [**GitHub Issues**](https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot/issues) | Bug reports, feature requests | 24-48 hours |
| 💬 **Discussions** | Questions, ideas, showcase | Community-driven |
| �📧 **Email** | Private inquiries | 2-3 business days |
| 📚 **Documentation** | Self-service guides | Instant |

### 🌟 Show Your Support

If this project helped you, please consider:

- ⭐ **Star this repository** on GitHub
- 🐦 **Share on social media** with `#GeminiAI #Chatbot`
- 🍴 **Fork and improve** - contributions welcome!
- � **Write a blog post** about your experience

---

## 🎓 Learning Resources

> **"Want to understand how it works? Check out these resources!"**

### 📖 Documentation

- 🤖 [Google Gemini AI Docs](https://ai.google.dev/docs)
- 🌐 [Flask Documentation](https://flask.palletsprojects.com/)
- 💾 [SQLite Tutorial](https://www.sqlitetutorial.net/)
- 🎨 [CSS Grid & Flexbox](https://css-tricks.com/)

### 🎬 Video Tutorials (Recommended)

- [Building Chatbots with Gemini AI](https://www.youtube.com/results?search_query=gemini+ai+chatbot)
- [Flask REST API Tutorial](https://www.youtube.com/results?search_query=flask+rest+api)
- [Modern JavaScript for Beginners](https://www.youtube.com/results?search_query=javascript+tutorial)

### 📚 Related Projects

- [LangChain](https://github.com/langchain-ai/langchain) - Framework for LLM applications
- [Rasa](https://github.com/RasaHQ/rasa) - Open-source conversational AI
- [Botpress](https://github.com/botpress/botpress) - Building chatbots

---

## 🏆 Credits & Acknowledgments

> **"Built with love and powered by amazing technologies"**

### 🙏 Special Thanks To:

- 🤖 **Google Gemini AI** - For the incredible AI engine
- 🌐 **Flask Team** - For the lightweight web framework
- 💾 **SQLite** - For the embedded database
- 🎨 **Font Awesome** - For the beautiful icons
- 👥 **Open Source Community** - For inspiration and support

### 👨‍💻 Developer

**Ayush Pandey**
- GitHub: [@ayushpandey101](https://github.com/ayushpandey101)
- Project: [Unthinkable Assignment](https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot)

---

## 🎯 Project Goals

> **"This project demonstrates real-world application of AI in customer support"**

### What We Achieved:

- ✅ **Production-ready chatbot** with 89+ FAQ responses
- ✅ **Smart AI integration** using Google Gemini
- ✅ **Modern UI/UX** with dark mode support
- ✅ **Scalable architecture** using Flask & SQLite
- ✅ **Comprehensive documentation** for easy setup

### What You Can Learn:

- 🎓 **AI Integration** - How to use Gemini AI in real applications
- 🎓 **Full-Stack Development** - Frontend + Backend + Database
- 🎓 **API Design** - RESTful endpoints with Flask
- 🎓 **Session Management** - Tracking user conversations
- 🎓 **Error Handling** - Fallback systems and out-of-scope detection

---

<div align="center">

---

### 🌟 **"The future of customer support is intelligent, instant, and always available."** 🌟

---

**Made with ❤️ using Google Gemini AI**

**© 2025 Unthinkable Assignment Project**

**Project Repository:** [github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot](https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot)

---

### Quick Links

[⬆ Back to Top](#-ai-customer-support-chatbot) • 
[📦 Installation](#-installation-guide) • 
[🐛 Issues](https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot/issues) • 
[⭐ Star on GitHub](https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot)

---

**If this project helped you, please consider giving it a ⭐ star!**

Thank you for using AI Customer Support Chatbot! 🚀

---

</div>
