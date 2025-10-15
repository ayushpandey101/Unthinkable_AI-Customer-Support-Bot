<div align="center">

# 🤖 AI Customer Support Chatbot

**A modern, intelligent customer support chatbot powered by Google Gemini AI**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![AI](https://img.shields.io/badge/AI-Google%20Gemini-orange.svg)](https://ai.google.dev/)
[![GitHub](https://img.shields.io/badge/GitHub-Repo-black.svg)](https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot)

</div>

> 💡 **"The future of customer support is here - intelligent, instant, and available 24/7."**

This chatbot leverages Google's cutting-edge Gemini AI to provide human-like support with 89+ pre-trained responses and smart context awareness.

---

## ✨ Features

-   **🤖 Intelligent AI**: Powered by **Google Gemini AI** for context-aware, human-like conversations.
-   **📚 Comprehensive Support**: Comes with **89 FAQ entries** across 12 topic categories.
-   **💬 Rich Interface**: Modern, responsive design with **Light/Dark mode**, typing indicators, and confidence scoring.
-   **🔐 Enterprise Ready**: Includes session management, conversation history, and a local SQLite database for privacy.
-   **🧠 Smart Detection**: Features a smart fallback system and out-of-scope detection to handle any query.

---

## 🎬 Live Demo

The chatbot features a clean, modern interface with a floating widget that can be minimized or expanded.

<img width="1851" height="915" alt="Chatbot-img-first-page" src="https://github.com/user-attachments/assets/878471a4-168e-4647-8255-69ab5dd73a87" />

<img width="1861" height="940" alt="image" src="https://github.com/user-attachments/assets/45ec7a82-bbb8-450b-9e7c-e4cf1afec120" />

<img width="1854" height="929" alt="image" src="https://github.com/user-attachments/assets/4589599b-8a9d-4625-b3d7-4dcbdce710cb" />

<img width="1893" height="938" alt="image" src="https://github.com/user-attachments/assets/a8dd0115-e982-4155-bbcb-3c38c41270e0" />

---

## 🚀 Getting Started in 5 Minutes

### Prerequisites

-   Python 3.11+
-   Git
-   Google Gemini API Key ([Get one here](https://makersuite.google.com/app/apikey))

### Installation

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot.git](https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot.git)
    cd Unthinkable_AI-Customer-Support-Bot
    ```

2.  **Create and Activate Virtual Environment**
    ```bash
    # Create the environment
    python -m venv venv

    # Activate it
    # Windows
    venv\Scripts\activate
    # macOS / Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Your API Key**
    -   Rename `.env.example` to `.env`.
    -   Open the `.env` file and paste your `GEMINI_API_KEY`.

5.  **Run the Application**
    ```bash
    python app.py
    ```
    Now, open your browser and go to **http://localhost:5000**.

---

## 🛠️ Tech Stack

<table>
<tr>
<td align="center" width="25%">
<img src="https://img.icons8.com/color/96/000000/python.png" width="48"><br>
<b>Python 3.11+</b>
</td>
<td align="center" width="25%">
<img src="https://img.icons8.com/ios/50/000000/flask.png" width="48"><br>
<b>Flask 3.0.0</b>
</td>
<td align="center" width="25%">
<img src="https://img.icons8.com/color/96/000000/google-logo.png" width="48"><br>
<b>Gemini AI</b>
</td>
<td align="center" width="25%">
<img src="https://img.icons8.com/ios/50/000000/database.png" width="48"><br>
<b>SQLite</b>
</td>
</tr>
</table>

---

## 🎨 Customization

-   **Update FAQs**: Edit `faqs.json` to add or modify questions and answers.
-   **Change AI Behavior**: Adjust temperature and other parameters in `llm/llm_service.py`.
-   **Modify Color Theme**: Change the CSS variables at the top of `static/styles.css`.

---

<details>
<summary><b>🐛 Troubleshooting (Click to Expand)</b></summary>

> **"Encountering issues? Don't worry - most problems have quick fixes!"**

### ❌ Issue: Gemini API Error (404)
**Solutions:**
1.  **Verify API Key**: Double-check your key in the `.env` file.
2.  **Update Model Name**: In `llm/llm_service.py`, try changing `'gemini-pro'` to `'gemini-1.5-flash'` or `'gemini-1.5-pro'`.
3.  **Check API Access**: Ensure the Gemini API is enabled in your Google AI Studio account.

---

### ❌ Issue: Port Already in Use (Errno 48)
**Solution:**
- **Change Port**: Edit the last line of `app.py` to `app.run(port=5001, debug=True)`.
- **Kill Existing Process**: Use `taskkill` (Windows) or `kill -9` (macOS/Linux) to stop the process using port 5000.

---

### ❌ Issue: Module Not Found
**Solution:**
- Ensure your virtual environment is activated (`(venv)` should appear in your terminal).
- Re-run `pip install -r requirements.txt`.

---

### 🆘 Still Having Issues?
- **Open an issue** on the [GitHub repository](https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot/issues).
- Please include your Python version, OS, and the full error message.

</details>

---

## 👨‍💻 Developer

**Ayush Pandey**
- GitHub: [@ayushpandey101](https://github.com/ayushpandey101)
- Project Repository: [AI-Customer-Support-Bot](https://github.com/ayushpandey101/Unthinkable_AI-Customer-Support-Bot)

<div align="center">

---
### 🌟 **"Thank You!"** 🌟
---

</div>
