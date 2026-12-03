from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

promt = ChatPromptTemplate.from_messages(
    [
        ("system",'you are helpful assistent, please respond to the question'),
        ("user","question:{question}")
    ]
)

#streamlit framework
st.title("This is my first chatbot using ollama and Gemma2:2b")
input_text = st.text_input("Ask question to my GPT")

#Ollama model integration
llm=Ollama(model ="gemma2:2b")
out_parser = StrOutputParser()
chain = promt | llm | out_parser

if input_text:
    st.write(chain.invoke({'question':input_text}))