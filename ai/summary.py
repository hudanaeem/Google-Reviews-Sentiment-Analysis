import streamlit as st
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


def generate_summary(filtered_df):

    reviews = "\n".join(filtered_df["Review"])

    prompt = f"""
You are a restaurant business analyst.

Analyze the customer reviews below.

Customer Reviews:

{reviews}

Provide:

1. Overall customer satisfaction

2. Top 5 strengths

3. Top 5 weaknesses

4. Recommendation for the restaurant owner.

Keep the answer concise.
"""

    response = llm.invoke(prompt)

    st.header("🤖 AI Business Summary")

    st.write(response.content)