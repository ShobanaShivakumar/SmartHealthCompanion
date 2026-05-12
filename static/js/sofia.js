async function sendMessage() {
    const input = document.getElementById('userInput');
    const messages = document.getElementById('messages');
    const userMessage = input.value.trim();
    
    if (!userMessage) return;
    
    // Add user message
    messages.innerHTML += `<div class="message user-message">${userMessage}</div>`;
    input.value = '';
    
    // Get Sofia's response
    const response = await fetch('/chat', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({message: userMessage})
    });
    
    const data = await response.json();
    
    // Add Sofia's response
    messages.innerHTML += `<div class="message bot-message">${data.reply}</div>`;
    
    // Speak response
    speakText(data.reply);
    
    // Scroll to bottom
    messages.scrollTop = messages.scrollHeight;
}

function speakText(text) {
    if ('speechSynthesis' in window) {
        const speech = new SpeechSynthesisUtterance(text);
        speech.rate = 1;
        speech.pitch = 1.1;
        window.speechSynthesis.speak(speech);
    }
}
// static/js/sofia.js - ENHANCED VERSION
async function sendMessage() {
    const input = document.getElementById('userInput');
    const messages = document.getElementById('messages');
    const userMessage = input.value.trim();
    
    if (!userMessage) return;
    
    // Add user message to chat
    const userMsgElement = document.createElement('div');
    userMsgElement.className = 'message user-message';
    userMsgElement.textContent = userMessage;
    messages.appendChild(userMsgElement);
    
    // Clear input
    input.value = '';
    
    // Add typing indicator
    const typingElement = document.createElement('div');
    typingElement.className = 'message bot-message typing';
    typingElement.innerHTML = '<div class="typing-dots"><span></span><span></span><span></span></div>';
    messages.appendChild(typingElement);
    messages.scrollTop = messages.scrollHeight;
    
    try {
        // Get Sofia's response
        const response = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({message: userMessage})
        });
        
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
        
        const data = await response.json();
        
        // Remove typing indicator
        typingElement.remove();
        
        // Add Sofia's response
        const botMsgElement = document.createElement('div');
        botMsgElement.className = 'message bot-message';
        botMsgElement.textContent = data.reply;
        messages.appendChild(botMsgElement);
        
        // Speak response
        speakText(data.reply);
        
    } catch (error) {
        console.error('Error:', error);
        // Remove typing indicator
        typingElement.remove();
        
        // Add error message
        const errorElement = document.createElement('div');
        errorElement.className = 'message bot-message';
        errorElement.textContent = "Sorry, I'm having trouble connecting. Please try again! 💙";
        messages.appendChild(errorElement);
    }
    
    // Scroll to bottom
    messages.scrollTop = messages.scrollHeight;
}

function speakText(text) {
    if ('speechSynthesis' in window) {
        // Cancel any ongoing speech
        window.speechSynthesis.cancel();
        
        const speech = new SpeechSynthesisUtterance(text);
        speech.rate = 0.9;
        speech.pitch = 1.1;
        speech.volume = 1;
        speech.lang = 'en-US';
        
        // Try to get a female voice
        const voices = window.speechSynthesis.getVoices();
        const femaleVoice = voices.find(voice => 
            voice.name.includes('Female') || 
            voice.name.includes('Microsoft Zira') ||
            voice.name.includes('Google UK English Female')
        );
        
        if (femaleVoice) {
            speech.voice = femaleVoice;
        }
        
        window.speechSynthesis.speak(speech);
    }
}

// Enter key support
document.getElementById('userInput').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

// Auto-focus on input
document.addEventListener('DOMContentLoaded', function() {
    const input = document.getElementById('userInput');
    if (input) {
        input.focus();
    }
});

// Enter key support
document.getElementById('userInput').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') sendMessage();
});