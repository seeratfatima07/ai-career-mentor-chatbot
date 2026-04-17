# AI Career Mentor Chatbot 🤖

An AI-powered career guidance chatbot that helps students explore learning paths in Artificial Intelligence, programming, and technology.

Built using **Python, Streamlit, LangChain, and OpenAI API**, the chatbot provides intelligent responses and demonstrates how Large Language Models (LLMs) can be integrated into an interactive web application.

## Features
- Conversational AI chatbot
- Streamlit web interface
- OpenAI GPT model integration
- Session-based chat history
- Clean and interactive UI

## How It Works

1. The user enters a question about AI careers in the Streamlit interface.
2. The application stores conversation history using Streamlit session state.
3. The chat history is converted into a list of messages (System, Human, AI).
4. These messages are sent to the OpenAI GPT model using LangChain.
5. The model generates a response which is displayed in the chat interface.

This architecture demonstrates how Large Language Models (LLMs) can be integrated into interactive applications.


## Tech Stack
- Python
- Streamlit
- LangChain
- OpenAI API

## Installation

Clone the repository:
git clone <your-repository-url>

cd ai-mentor-chatbot

Install dependencies:
pip install -r requirements.txt


Run the application:
streamlit run streamlit_app.py

## Note
The OpenAI API key is stored in `.streamlit/secrets.toml` and is not included in this repository for security reasons.

## API Key Setup

This project requires an OpenAI API key.

Create a file:
.streamlit/secrets.toml

Add key:
OPENAI_API_KEY="your_api_key_here"

## Demo

![AI Career Mentor Chatbot](demo.png)
