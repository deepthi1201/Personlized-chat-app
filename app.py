from flask import Flask, render_template, request, jsonify, session, redirect
from flask_socketio import SocketIO, emit
from chatbot import generate_response, chatbot
from context_manager import init_db, get_context, update_context
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'super_secret_key')
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Initialize database
init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        username = request.form["username"].strip()
        if username:
            session["username"] = username
            return redirect("/chat")
    return render_template("index.html")

@app.route("/chat")
def chat():
    if "username" not in session:
        return redirect("/")
    context = get_context(session["username"])
    return render_template("chat.html", context=context)

@app.route("/update_preferences", methods=["POST"])
def update_preferences():
    if "username" not in session:
        return jsonify({"success": False, "error": "Not logged in"})
    
    username = session["username"]
    name = request.form.get("name", "").strip()
    topic = request.form.get("topic", "").strip()
    
    update_context(username, name, topic)
    # Clear chat session to apply new context
    chatbot.clear_chat_session(username)
    return jsonify({"success": True})

@socketio.on('user_message')
def handle_message(data):
    if "username" not in session:
        emit('bot_response', {'message': 'Please log in to continue.'})
        return
    
    username = session["username"]
    user_message = data.get('message', '').strip()
    
    if not user_message:
        return
    
    # Get user context
    context = get_context(username)
    
    # Generate response
    response = generate_response(user_message, context, username)
    
    # Emit the response back to the client
    emit('bot_response', {'message': response})

@app.route("/logout")
def logout():
    if "username" in session:
        # Clear the chat session before logging out
        chatbot.clear_chat_session(session["username"])
        session.pop("username", None)
    return redirect("/")

if __name__ == "__main__":
    # Check for required environment variables
    if not os.getenv('GOOGLE_API_KEY'):
        print("Warning: GOOGLE_API_KEY not set in environment variables")
    
    # Run the application
    socketio.run(app, debug=True)
