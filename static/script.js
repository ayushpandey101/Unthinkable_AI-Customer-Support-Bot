let sessionId = null;
let isEscalated = false;
let waitingForResolution = false;
let messageCount = 0;
let lastBotMessageType = null;
let isChatOpen = false;
let faqData = [];
let navigationStack = [];

function toggleTheme() {
    const body = document.body;
    const themeToggle = document.getElementById('themeToggle');
    const icon = themeToggle.querySelector('i');
    
    body.classList.toggle('dark-mode');
    
    if (body.classList.contains('dark-mode')) {
        icon.classList.remove('fa-moon');
        icon.classList.add('fa-sun');
        localStorage.setItem('theme', 'dark');
    } else {
        icon.classList.remove('fa-sun');
        icon.classList.add('fa-moon');
        localStorage.setItem('theme', 'light');
    }
}

function loadTheme() {
    const savedTheme = localStorage.getItem('theme');
    const body = document.body;
    const themeToggle = document.getElementById('themeToggle');
    
    if (themeToggle) {
        const icon = themeToggle.querySelector('i');
        
        if (savedTheme === 'dark') {
            body.classList.add('dark-mode');
            icon.classList.remove('fa-moon');
            icon.classList.add('fa-sun');
        }
    }
}

window.onload = async () => {
    loadTheme();
    await createSession();
    await loadFAQData();
    setupEventListeners();
    showMainCategories();
};

function setupEventListeners() {
    document.getElementById('messageInput').addEventListener('focus', () => {
        const messagesContainer = document.getElementById('chatMessages');
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    });
}

async function loadFAQData() {
    try {
        const response = await fetch('/api/faqs');
        if (response.ok) {
            faqData = await response.json();
            console.log('Loaded FAQ data:', faqData.length, 'items');
        }
    } catch (error) {
        console.error('Error loading FAQ data:', error);
    }
}

function toggleChat() {
    const chatContainer = document.getElementById('chatContainer');
    const chatWidget = document.getElementById('chatWidget');
    
    isChatOpen = !isChatOpen;
    
    if (isChatOpen) {
        chatContainer.classList.add('open');
        chatWidget.style.display = 'none';
        setTimeout(() => {
            document.getElementById('messageInput').focus();
        }, 400);
    } else {
        chatContainer.classList.remove('open');
        setTimeout(() => {
            chatWidget.style.display = 'block';
        }, 300);
    }
}

function minimizeChat() {
    toggleChat();
}

function scrollToFeatures() {
    const featuresSection = document.getElementById('features');
    if (featuresSection) {
        featuresSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
}

async function createSession() {
    try {
        const response = await fetch('/api/session/create', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ user_info: { browser: navigator.userAgent } })
        });

        const data = await response.json();
        sessionId = data.session_id;
        document.getElementById('sessionId').textContent = sessionId.substring(0, 8) + '...';
    } catch (error) {
        console.error('Error creating session:', error);
        showNotification('Failed to initialize chat. Please refresh the page.', 'error');
    }
}

async function sendMessage() {
    const input = document.getElementById('messageInput');
    const message = input.value.trim();

    if (!message || !sessionId || isEscalated) return;

    addMessage('user', message);
    input.value = '';
    messageCount++;

    document.getElementById('quickActions').style.display = 'none';
    const welcome = document.querySelector('.welcome-message');
    if (welcome && messageCount === 1) {
        welcome.style.animation = 'fadeIn 0.3s ease-out reverse';
        setTimeout(() => welcome.remove(), 300);
    }

    if (checkNoMoreHelp(message)) {
        handleNoMoreHelp();
        return;
    }

    if (waitingForResolution) {
        handleResolutionResponse(message);
        return;
    }

    showTypingIndicator();

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                session_id: sessionId,
                message: message
            })
        });

        const data = await response.json();
        
        hideTypingIndicator();
        addMessage('assistant', data.response, data.confidence);
        checkForResolution(data);

        if (data.escalated) {
            handleEscalation(data);
        }

    } catch (error) {
        hideTypingIndicator();
        console.error('Error sending message:', error);
        addMessage('assistant', '❌ Sorry, I encountered an error. Please try again.');
    }
}

function addMessage(role, content, confidence = null) {
    const messagesContainer = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;

    const now = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    
    const avatarIcon = role === 'assistant' ? 
        '<i class="fas fa-robot"></i>' : 
        '<i class="fas fa-user"></i>';
    
    let confidenceBadge = '';
    if (confidence !== null && role === 'assistant') {
        const confidencePercent = Math.round(confidence * 100);
        let badgeClass = 'confidence-badge';
        if (confidencePercent < 50) badgeClass += ' low';
        else if (confidencePercent < 75) badgeClass += ' medium';
        
        confidenceBadge = `
            <span class="${badgeClass}">
                <i class="fas fa-brain"></i>
                ${confidencePercent}%
            </span>
        `;
    }

    messageDiv.innerHTML = `
        <div class="message-avatar">${avatarIcon}</div>
        <div class="message-wrapper">
            <div class="message-content">${formatMessage(content)}</div>
            <div class="message-footer">
                <span class="message-time">${now}</span>
                ${confidenceBadge}
            </div>
        </div>
    `;

    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function formatMessage(content) {
    content = content.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    content = content.replace(/\n/g, '<br>');
    return content;
}

function showTypingIndicator() {
    const messagesContainer = document.getElementById('chatMessages');
    const indicator = document.createElement('div');
    indicator.id = 'typingIndicator';
    indicator.className = 'typing-indicator-wrapper';
    
    const thinkingMessages = [
        '🤔 Thinking...',
        '💭 Processing your request...',
        '🔍 Searching for the best solution...',
        '✨ Crafting a helpful response...',
        '🧠 Analyzing your question...'
    ];
    
    const randomMessage = thinkingMessages[Math.floor(Math.random() * thinkingMessages.length)];
    
    indicator.innerHTML = `
        <div class="message-avatar" style="background: linear-gradient(135deg, #0d9488 0%, #14b8a6 100%); color: white;">
            <i class="fas fa-robot"></i>
        </div>
        <div class="typing-indicator-container">
            <div class="typing-indicator show">
                <span></span>
                <span></span>
                <span></span>
            </div>
            <div class="thinking-message">${randomMessage}</div>
        </div>
    `;
    messagesContainer.appendChild(indicator);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function hideTypingIndicator() {
    const indicator = document.getElementById('typingIndicator');
    if (indicator) {
        indicator.style.animation = 'messageSlide 0.2s ease-out reverse';
        setTimeout(() => indicator.remove(), 200);
    }
}

function checkNoMoreHelp(message) {
    const messageLower = message.toLowerCase();
    
    const noHelpKeywords = [
        'no thank',
        'no thanks',
        'no thx',
        "i'm good",
        "i'm fine",
        "that's all",
        "that is all",
        'no more help',
        "don't need",
        "dont need",
        'nothing else',
        'all good',
        'all set',
        "that's it",
        "that is it",
        'goodbye',
        'bye',
        'see you',
        'have a good',
        'no, thank you',
        "i'm done",
        "we're done",
        'nothing more',
        'no help needed',
        'no further',
        'that will be all'
    ];
    
    const simpleNo = /^no[\s,!.]*$/i.test(message);
    const hasNoHelpKeyword = noHelpKeywords.some(keyword => messageLower.includes(keyword));
    
    return hasNoHelpKeyword || simpleNo;
}

function handleNoMoreHelp() {
    showTypingIndicator();
    
    setTimeout(() => {
        hideTypingIndicator();
        
        const thankYouMessages = [
            "🙏 <strong>Thank you for chatting with us!</strong><br><br>I'm glad I could assist you today. If you need any help in the future, don't hesitate to reach out. Have a wonderful day! 😊",
            "💙 <strong>Thank you for using our support!</strong><br><br>It was a pleasure helping you. Feel free to come back anytime you have questions. Take care! ✨",
            "🌟 <strong>Thanks for reaching out!</strong><br><br>I hope I was able to help you. Remember, I'm here 24/7 whenever you need assistance. Have a great day! 🎉",
            "✨ <strong>Thank you!</strong><br><br>I'm happy I could help you today. Don't hesitate to return if you need anything else. Wishing you all the best! 😊"
        ];
        
        const randomMessage = thankYouMessages[Math.floor(Math.random() * thankYouMessages.length)];
        
        addMessage('assistant', randomMessage);
        
        setTimeout(() => {
            addMessage('assistant', '💬 <em>Need help with something else? Just type your question anytime!</em>');
        }, 2000);
    }, 1000);
}

// ===== RESOLUTION HANDLING =====
function checkForResolution(data) {
    // Ask for resolution after providing a solution (every 2-3 exchanges)
    if (messageCount >= 3 && messageCount % 2 === 1 && !waitingForResolution) {
        // Check if the response contains solution indicators
        const solutionKeywords = ['try', 'follow', 'step', 'click', 'go to', 'reset', 'update', 'here\'s how', 'solution', 'fix'];
        const response = data.response.toLowerCase();
        const hasSolution = solutionKeywords.some(keyword => response.includes(keyword));

        if (hasSolution) {
            setTimeout(() => {
                askForResolution();
            }, 1500);
        }
    }
}

function askForResolution() {
    waitingForResolution = true;
    showTypingIndicator();
    
    setTimeout(() => {
        hideTypingIndicator();
        addResolutionButtons();
    }, 1000);
}

function addResolutionButtons() {
    const messagesContainer = document.getElementById('chatMessages');
    const resolutionDiv = document.createElement('div');
    resolutionDiv.id = 'resolutionPrompt';
    resolutionDiv.className = 'message assistant';
    resolutionDiv.innerHTML = `
        <div class="message-avatar" style="background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%); color: white;">
            <i class="fas fa-robot"></i>
        </div>
        <div class="message-wrapper">
            <div class="message-content" style="background: white; color: #1f2937; border: 2px solid #6366f1; box-shadow: 0 4px 20px rgba(99, 102, 241, 0.25);">
                <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 12px;">
                    <i class="fas fa-question-circle" style="font-size: 20px; color: #6366f1;"></i>
                    <strong style="font-size: 15px; color: #1f2937;">Did this resolve your issue?</strong>
                </div>
                <div style="display: flex; gap: 12px; margin-top: 16px; flex-wrap: wrap;">
                    <button onclick="handleResolutionClick('yes')" class="resolution-btn-yes" style="
                        flex: 1;
                        min-width: 140px;
                        padding: 14px 24px;
                        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
                        color: white;
                        border: none;
                        border-radius: 14px;
                        cursor: pointer;
                        font-weight: 700;
                        font-size: 14px;
                        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
                        box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        gap: 8px;
                    ">
                        <i class="fas fa-check-circle" style="font-size: 16px;"></i>
                        <span>Yes, Resolved!</span>
                    </button>
                    <button onclick="handleResolutionClick('no')" class="resolution-btn-no" style="
                        flex: 1;
                        min-width: 140px;
                        padding: 14px 24px;
                        background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
                        color: white;
                        border: none;
                        border-radius: 14px;
                        cursor: pointer;
                        font-weight: 700;
                        font-size: 14px;
                        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
                        box-shadow: 0 4px 12px rgba(245, 158, 11, 0.3);
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        gap: 8px;
                    ">
                        <i class="fas fa-times-circle" style="font-size: 16px;"></i>
                        <span>Not Yet</span>
                    </button>
                </div>
                <div style="margin-top: 12px; font-size: 12px; opacity: 0.7; text-align: center; color: #6b7280;">
                    <i class="fas fa-info-circle"></i> Let me know how I can better assist you
                </div>
            </div>
        </div>
    `;
    messagesContainer.appendChild(resolutionDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function handleResolutionClick(response) {
    // Remove resolution prompt
    const prompt = document.getElementById('resolutionPrompt');
    if (prompt) prompt.remove();

    waitingForResolution = false;

    if (response === 'yes') {
        showTypingIndicator();
        setTimeout(() => {
            hideTypingIndicator();
            addMessage('assistant', "🎉 <strong>Great! I'm happy I could help!</strong><br><br>Is there anything else you'd like assistance with today?");
        }, 800);
    } else {
        showTypingIndicator();
        setTimeout(() => {
            hideTypingIndicator();
            addMessage('assistant', "I understand. Let me provide more detailed help. <strong>Can you tell me specifically what's not working or what you need clarification on?</strong>");
        }, 800);
    }
}

function handleResolutionResponse(message) {
    const messageLower = message.toLowerCase();
    const yesKeywords = ['yes', 'yeah', 'yep', 'sure', 'resolved', 'fixed', 'worked', 'good', 'thanks', 'thank you'];
    const noKeywords = ['no', 'nope', 'not yet', 'still', 'doesn\'t work', 'didn\'t work', 'help', 'problem'];

    const isYes = yesKeywords.some(keyword => messageLower.includes(keyword));
    const isNo = noKeywords.some(keyword => messageLower.includes(keyword));

    waitingForResolution = false;

    if (isYes) {
        showTypingIndicator();
        setTimeout(() => {
            hideTypingIndicator();
            addMessage('assistant', "🎉 <strong>Wonderful! I'm glad I could help resolve your issue!</strong><br><br>Feel free to reach out anytime you need assistance. Is there anything else I can help you with?");
        }, 800);
    } else if (isNo) {
        showTypingIndicator();
        setTimeout(() => {
            hideTypingIndicator();
            addMessage('assistant', "No problem! Let's continue working on this together. <strong>Please provide more details about what's happening, and I'll do my best to help you further.</strong>");
        }, 800);
    } else {
        // If unclear, treat as a new question
        sendRegularMessage(message);
    }
}

async function sendRegularMessage(message) {
    showTypingIndicator();

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                session_id: sessionId,
                message: message
            })
        });

        const data = await response.json();
        
        hideTypingIndicator();
        addMessage('assistant', data.response, data.confidence);

        if (data.escalated) {
            handleEscalation(data);
        }

    } catch (error) {
        hideTypingIndicator();
        console.error('Error sending message:', error);
        addMessage('assistant', '❌ Sorry, I encountered an error. Please try again.');
    }
}

function handleEscalation(data) {
    isEscalated = true;
    document.getElementById('escalationBanner').style.display = 'flex';
    document.getElementById('sendBtn').disabled = true;
    document.getElementById('messageInput').disabled = true;
    document.getElementById('messageInput').placeholder = 'Conversation escalated...';
    document.getElementById('escalateBtn').disabled = true;

    if (data.conversation_summary) {
        setTimeout(() => {
            addMessage('assistant', `📋 <strong>Summary for Agent:</strong><br>${data.conversation_summary}`);
        }, 500);
    }
}

async function manualEscalate() {
    if (!sessionId || isEscalated) return;

    if (!confirm('Are you sure you want to escalate to a human agent?')) return;

    try {
        const response = await fetch(`/api/session/${sessionId}/escalate`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ reason: 'Manual escalation by user' })
        });

        const data = await response.json();
        addMessage('assistant', '✅ Your conversation has been escalated. A human agent will assist you shortly.');
        handleEscalation(data);

    } catch (error) {
        console.error('Error escalating:', error);
        showNotification('Failed to escalate. Please try again.', 'error');
    }
}

function sendQuickMessage(message) {
    if (!isChatOpen) {
        toggleChat();
        setTimeout(() => {
            document.getElementById('messageInput').value = message;
            sendMessage();
        }, 500);
    } else {
        document.getElementById('messageInput').value = message;
        sendMessage();
    }
}

function attachFile() {
    showNotification('File attachment coming soon!', 'info');
}

function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${type === 'error' ? '#ef4444' : '#3b82f6'};
        color: white;
        padding: 16px 24px;
        border-radius: 12px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.3);
        z-index: 10000;
        animation: slideIn 0.3s ease-out;
        font-size: 14px;
        font-weight: 600;
    `;
    notification.textContent = message;
    document.body.appendChild(notification);

    setTimeout(() => {
        notification.style.animation = 'slideIn 0.3s ease-out reverse';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

function handleKeyPress(event) {
    if (event.key === 'Enter' && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
}

function showMainCategories() {
    if (!faqData || faqData.length === 0) return;
    
    const categoryGroups = {
        'Password & Login': ['Password Reset', 'Account Recovery', 'Account'],
        'Billing & Payments': ['Billing & Payments', 'Billing'],
        'Technical Support': ['Technical Support', 'Technical'],
        'Features & Help': ['Feature Help', 'Features'],
        'Security & Privacy': ['Security'],
        'General Support': ['General']
    };
    
    const categoryIcons = {
        'Password & Login': '🔑',
        'Billing & Payments': '💳',
        'Technical Support': '🔧',
        'Features & Help': '✨',
        'Security & Privacy': '🔐',
        'General Support': '💬'
    };
    
    let menuHTML = `
        <div class="faq-menu">
            <div class="faq-header">
                <h3>👋 How can I help you today?</h3>
                <p>Choose a category to get started</p>
            </div>
            <div class="faq-categories">
    `;
    
    for (const [mainCat, subCats] of Object.entries(categoryGroups)) {
        const icon = categoryIcons[mainCat] || '📋';
        const count = faqData.filter(faq => subCats.includes(faq.category)).length;
        menuHTML += `
            <button class="category-btn" onclick="showCategoryTopics('${mainCat}')">
                <span class="category-icon">${icon}</span>
                <span class="category-name">${mainCat}</span>
                <span class="category-count">${count} topics</span>
            </button>
        `;
    }
    
    menuHTML += `
            </div>
        </div>
    `;
    
    addMessage('assistant', menuHTML);
    navigationStack = [];
}

function showCategoryTopics(mainCategory) {
    const categoryGroups = {
        'Password & Login': ['Password Reset', 'Account Recovery', 'Account'],
        'Billing & Payments': ['Billing & Payments', 'Billing'],
        'Technical Support': ['Technical Support', 'Technical'],
        'Features & Help': ['Feature Help', 'Features'],
        'Security & Privacy': ['Security'],
        'General Support': ['General']
    };
    
    const subCategories = categoryGroups[mainCategory] || [];
    console.log(`Loading topics for: ${mainCategory}`, subCategories);
    const topics = faqData.filter(faq => subCategories.includes(faq.category));
    console.log(`Found ${topics.length} topics:`, topics.map(t => t.category));
    
    navigationStack.push({type: 'main'});
    
    let menuHTML = `
        <div class="faq-menu">
            <div class="faq-breadcrumb">
                <span onclick="showMainCategories()">Home</span> / <strong>${mainCategory}</strong>
            </div>
            <div class="faq-topics">
    `;
    
    topics.forEach(topic => {
        const shortQuestion = topic.question.substring(0, 60) + (topic.question.length > 60 ? '...' : '');
        menuHTML += `
            <button class="topic-btn" onclick="showFAQAnswer(${topic.id})">
                <span class="topic-icon">❓</span>
                <span class="topic-text">${shortQuestion}</span>
                <span class="topic-arrow">→</span>
            </button>
        `;
    });
    
    menuHTML += `
            </div>
            <div class="faq-actions">
                <button class="back-btn" onclick="showMainCategories()">
                    ← Back to Categories
                </button>
            </div>
        </div>
    `;
    
    addMessage('assistant', menuHTML);
}

function showFAQAnswer(faqId) {
    const faq = faqData.find(f => f.id === faqId);
    if (!faq) return;
    
    navigationStack.push({type: 'topic', category: faq.category});
    
    const formattedAnswer = formatAnswer(faq.answer);
    
    let answerHTML = `
        <div class="faq-answer">
            <div class="faq-breadcrumb">
                <span onclick="showMainCategories()">Home</span> / 
                <span>${faq.category}</span>
            </div>
            <div class="answer-content">
                <h4 class="answer-title">${faq.question}</h4>
                <div class="answer-text">${formattedAnswer}</div>
            </div>
            <div class="faq-actions">
                <button class="back-btn" onclick="goBackInNavigation()">
                    ← Back to Topics
                </button>
                <button class="home-btn" onclick="showMainCategories()">
                    🏠 Main Menu
                </button>
            </div>
        </div>
    `;
    
    addMessage('assistant', answerHTML);
}

function formatAnswer(answer) {
    return answer
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\n\n/g, '<br><br>')
        .replace(/\n/g, '<br>')
        .replace(/• /g, '<span style="margin-left: 1em;">• </span>');
}

function goBackInNavigation() {
    if (navigationStack.length > 0) {
        navigationStack.pop();
        if (navigationStack.length === 0) {
            showMainCategories();
        } else {
            const prev = navigationStack[navigationStack.length - 1];
            if (prev.type === 'main') {
                showMainCategories();
            }
        }
    } else {
        showMainCategories();
    }
}
