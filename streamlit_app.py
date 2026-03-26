from itertools import zip_longest
import streamlit as st
from streamlit_chat import message
from langchain_community.chat_models import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage


# Get OpenAI API key from secrets
openapi_key = st.secrets["OPENAI_API_KEY"]

# Streamlit page configuration
st.set_page_config(page_title="AI Career Mentor Chatbot")
st.title("AI Career Mentor Chatbot 🤖")

st.markdown(
"""
    💡 **Ask me about:**
    - AI Engineer career roadmap
    - Machine Learning vs Deep Learning
    - Skills needed for AI internships
    - Learning Python for AI
"""
)

# Initialize session state variables
if 'generated' not in st.session_state:
    st.session_state['generated'] = []

if 'past' not in st.session_state:
    st.session_state['past'] = []

if "entered_prompt" not in st.session_state:
    st.session_state["entered_prompt"] = ""

# Clear chat button
if st.button("Clear Chat"):
    st.session_state["generated"] = []
    st.session_state["past"] = []

# Initialize ChatOpenAI model
chat = ChatOpenAI(
    temperature=0.5,
    model_name="gpt-3.5-turbo",
    openai_api_key=openapi_key
)

def build_message_list():
    """
    Build conversation history with system + user + AI messages
    """

    messages = [SystemMessage(
        content="""
                    You are an AI Career Mentor who helps students learn AI, Machine Learning,
                    Deep Learning, and programming careers.

                    Your responsibilities:
                    - Guide students toward AI and tech careers
                    - Explain learning paths clearly
                    - Suggest skills and technologies to learn
                    - Help with internship preparation

                    Rules:
                    - Keep responses concise (under 100 words)
                    - Stay focused on AI, programming, and technology
                    - Be friendly and supportive
                """
    )]

    for human_msg, ai_msg in zip_longest(
        st.session_state.get('past', []),
        st.session_state.get('generated', [])
    ):
        if human_msg is not None:
            messages.append(HumanMessage(content=human_msg))

        if ai_msg is not None:
            messages.append(AIMessage(content=ai_msg))

    return messages


def generate_response():
    """
    Generate AI response
    """

    messages = build_message_list()

    ai_response = chat(messages)

    return ai_response.content


def submit():
    """
    Handle user input submission
    """

    st.session_state.entered_prompt = st.session_state.prompt_input
    st.session_state.prompt_input = ""


# User input box
st.text_input(
    "You:",
    key="prompt_input",
    placeholder="Ask about AI careers, machine learning, internships...",
    on_change=submit
)

if st.session_state.entered_prompt != "":
    user_query = st.session_state.entered_prompt

    st.session_state.past.append(user_query)

    output = generate_response()

    st.session_state.generated.append(output)


# Display chat history
if st.session_state['generated']:
    for i in range(len(st.session_state['generated']) - 1, -1, -1):

        message(st.session_state["generated"][i], key=str(i))

        message(
            st.session_state['past'][i],
            is_user=True,
            key=str(i) + "_user"
        )