import os
import streamlit as st
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

## LangSmith tracking (only if a key exists)
langchain_key = os.getenv("LANGCHAIN_API_KEY")
if langchain_key:
    os.environ["LANGCHAIN_API_KEY"] = langchain_key
    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_PROJECT"] = "Simple Q&A Chatbot With Ollama"

## Prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please respond to the user queries."),
        ("user", "Question: {question}"),
    ]
)

def generate_response(question, model_name, temperature, max_tokens):
    llm = ChatOllama(
        model=model_name,
        temperature=temperature,
        num_predict=max_tokens,
    )
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"question": question})

## UI
st.title("Q&A Chatbot With Ollama")

model_name = st.sidebar.selectbox("Select open source model", ["gemma2:2b"])
temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.7)
max_tokens = st.sidebar.slider("Max Tokens", 50, 1000, 300)

st.write("Go ahead and ask any question")
user_input = st.text_input("You:")

if user_input:
    with st.spinner("Generating response..."):
        try:
            st.write(generate_response(user_input, model_name, temperature, max_tokens))
        except Exception as e:
            st.error(f"Something went wrong. Is Ollama running and is the model pulled?\n\n{e}")
else:
    st.write("Please provide the user input")