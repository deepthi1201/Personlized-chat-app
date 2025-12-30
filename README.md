# Personalized Chatbot

A modern, context-aware chatbot application that provides personalized responses based on user preferences and conversation history using Google's Gemini AI.

## Features

- Real-time chat interface using WebSocket
- Personalized responses based on user context using Google's Gemini AI
- Modern, responsive UI using Bootstrap
- Conversation history tracking
- User preference management
- Secure session handling

## Prerequisites

- Python 3.8 or higher
- Google API key (for Gemini AI)
- pip (Python package manager)

## Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd personalized_chatbot
```

2. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and add your environment variables:
```
GOOGLE_API_KEY=your_google_api_key_here
FLASK_SECRET_KEY=your_flask_secret_key_here
FLASK_ENV=development
```

To get a Google API key for Gemini:
1. Go to https://makersuite.google.com/app/apikey
2. Create a new API key
3. Copy the key and paste it in your `.env` file

## Running the Application

1. Make sure your virtual environment is activated
2. Start the application:
```bash
python app.py
```
3. Open your web browser and navigate to `http://localhost:5000`

## Usage

1. Enter a username on the login page
2. Set your name and favorite topic in the chat interface
3. Start chatting! The bot will remember your preferences and provide personalized responses

## Security Notes

- Never commit your `.env` file or expose your API keys
- The application uses secure session management
- All user data is stored locally in SQLite database

## Development

- The application uses Flask for the backend
- WebSocket (Flask-SocketIO) for real-time communication
- Google's Gemini AI for response generation
- Bootstrap 5 for the frontend
- SQLite for data storage

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details. 