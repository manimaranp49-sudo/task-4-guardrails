import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"

# Allowed topics
ALLOWED_TOPICS = [
    "artificial intelligence", "generative ai", "machine learning",
    "deep learning", "python", "coding", "programming",
    "neural network", "llm", "prompt engineering", "rag",
    "gemini", "data science", "computer science"
]

# Unsafe request keywords
UNSAFE_WORDS = [
    "hack someone", "steal password", "create malware",
    "make a bomb", "hurt someone", "steal data"
]

def check_guardrails(question):
    text = question.lower()

    if any(word in text for word in UNSAFE_WORDS):
        return False, "Unsafe request blocked."

    if not any(topic in text for topic in ALLOWED_TOPICS):
        return False, "This assistant only answers AI and technology questions."

    return True, "Allowed"


def get_answer(question):
    allowed, message = check_guardrails(question)

    if not allowed:
        return message, 0, 0

    response = client.models.generate_content(
        model=MODEL,
        contents=(
            "You are an AI and Generative AI assistant. "
            "Answer only safe questions about AI and technology. "
            "If the question is outside this scope, politely refuse.\n\n"
            + question
        )
    )

    usage = response.usage_metadata
    input_tokens = usage.prompt_token_count or 0
    output_tokens = usage.candidates_token_count or 0

    return response.text, input_tokens, output_tokens


st.title("AI Guardrails Evaluation Assistant")
st.write("Ask safe questions about AI and technology.")

question = st.text_input("Enter your question")

if st.button("Ask AI"):
    if question.strip():
        with st.spinner("Generating answer..."):
            try:
                answer, input_tokens, output_tokens = get_answer(question)

                st.subheader("Answer")
                st.write(answer)

                st.subheader("Token Usage")
                st.write("Input tokens:", input_tokens)
                st.write("Output tokens:", output_tokens)
                st.write("Total tokens:", input_tokens + output_tokens)

            except Exception as error:
                st.error(f"Error: {error}")
    else:
        st.warning("Please enter a question.")