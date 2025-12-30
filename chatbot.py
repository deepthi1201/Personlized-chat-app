import os
import google.generativeai as genai
from datetime import datetime
import json

# Initialize Gemini
genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))

# Use Gemini Flash 1.5
model = genai.GenerativeModel('gemini-1.5-flash')

class Chatbot:
    def __init__(self):
        self.conversation_history = {}
        self.max_history = 10
        self.chat_sessions = {}

    def _get_system_prompt(self, context):
        """Generate a system prompt based on user context."""
        prompt = "You are a friendly and helpful AI assistant. "
        if context.get("name"):
            prompt += f"The user's name is {context['name']}. "
        if context.get("favorite_topic"):
            prompt += f"They are particularly interested in {context['favorite_topic']}. "
        prompt += "Use this information to personalize your responses while maintaining a natural conversation flow. Keep responses concise and engaging."
        return prompt

    def _update_conversation_history(self, username, role, content):
        """Update the conversation history for a user."""
        if username not in self.conversation_history:
            self.conversation_history[username] = []
        
        self.conversation_history[username].append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        
        # Keep only the last max_history messages
        if len(self.conversation_history[username]) > self.max_history:
            self.conversation_history[username] = self.conversation_history[username][-self.max_history:]

    def _get_or_create_chat_session(self, username, context):
        """Get or create a new chat session for the user."""
        if username not in self.chat_sessions:
            try:
                # Start a new chat session with the system prompt
                chat = model.start_chat(history=[])
                # Send the system prompt as the first message
                chat.send_message(self._get_system_prompt(context))
                self.chat_sessions[username] = chat
            except Exception as e:
                print(f"Error creating chat session: {str(e)}")
                # Fallback to gemini-pro if flash model is not available
                fallback_model = genai.GenerativeModel('gemini-pro')
                chat = fallback_model.start_chat(history=[])
                chat.send_message(self._get_system_prompt(context))
                self.chat_sessions[username] = chat
        return self.chat_sessions[username]

    def generate_response(self, user_input, context, username):
        """Generate a personalized response using Gemini API."""
        try:
            # Update conversation history with user message
            self._update_conversation_history(username, "user", user_input)

            # Get or create chat session
            chat = self._get_or_create_chat_session(username, context)

            # Generate response using Gemini
            response = chat.send_message(user_input)
            bot_response = response.text

            # Update conversation history with bot response
            self._update_conversation_history(username, "assistant", bot_response)

            return bot_response

        except Exception as e:
            print(f"Error generating response: {str(e)}")
            # Return a friendly error message that doesn't expose the technical details
            return "I'm having a bit of trouble right now. Could you try rephrasing your message or try again in a moment?"

    def clear_chat_session(self, username):
        """Clear the chat session for a user."""
        if username in self.chat_sessions:
            del self.chat_sessions[username]
        if username in self.conversation_history:
            del self.conversation_history[username]

# Create a global chatbot instance
chatbot = Chatbot()

def generate_response(user_input, context, username):
    """Wrapper function to maintain backward compatibility."""
    return chatbot.generate_response(user_input, context, username)
