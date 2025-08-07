// Modern Chat UI logic for Personal Productivity Assistant

document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('chat-form');
  const input = document.getElementById('chat-input');
  const messages = document.getElementById('chat-messages');

  // Helper to add a message to the chat
  function addMessage(text, sender = 'user') {
    const msg = document.createElement('div');
    msg.className = `message ${sender}`;
    msg.textContent = text;
    messages.appendChild(msg);
    messages.scrollTop = messages.scrollHeight;
  }

  // Example: Welcome message from assistant
  addMessage('Hello! How can I help you today?', 'assistant');

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const userText = input.value.trim();
    if (!userText) return;
    addMessage(userText, 'user');
    input.value = '';
    input.focus();

    // Placeholder: Send userText to backend and get response
    addMessage('Thinking...', 'assistant');
    try {
      // Send request to backend
      const response = await fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: userText })
      });
      const data = await response.json();
      // Remove "Thinking..."
      messages.removeChild(messages.lastChild);
      addMessage(data.response || 'Sorry, I did not understand that.', 'assistant');
    } catch (err) {
      messages.removeChild(messages.lastChild);
      addMessage('Error connecting to assistant.', 'assistant');
    }
  });
});
