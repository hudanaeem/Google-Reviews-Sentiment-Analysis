import re
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

from collections import Counter
from wordcloud import WordCloud
from nltk.corpus import stopwords

import streamlit as st


# ---------------------------------------
# Clean Text
# ---------------------------------------
def clean_text(text):

    text = re.sub(
        r"[^a-zA-Z ]",
        "",
        text.lower()
    )

    stop_words = set(stopwords.words("english"))

    words = [
        word
        for word in text.split()
        if word not in stop_words
    ]

    return words


# ---------------------------------------
# Word Cloud
# ---------------------------------------
def create_wordcloud(filtered_df):

    text = " ".join(filtered_df["Review"])

    words = clean_text(text)

    wordcloud = WordCloud(
        width=900,
        height=400,
        background_color="white"
    ).generate(" ".join(words))

    st.subheader("☁️ Word Cloud")

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.imshow(wordcloud)

    ax.axis("off")

    st.pyplot(fig)


# ---------------------------------------
# Keyword Chart
# ---------------------------------------
def keyword_chart(filtered_df):

    text = " ".join(filtered_df["Review"])

    words = clean_text(text)

    counts = Counter(words)

    top = counts.most_common(10)

    top_df = pd.DataFrame(
        top,
        columns=["Word", "Count"]
    )

    fig = px.bar(
        top_df,
        x="Word",
        y="Count",
        title="Top 10 Keywords"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ---------------------------------------
# Positive Keywords
# ---------------------------------------
def positive_keywords(filtered_df):

    positive = filtered_df[
        filtered_df["Sentiment"] == "Positive"
    ]

    text = " ".join(positive["Review"])

    words = clean_text(text)

    counts = Counter(words)

    top = counts.most_common(10)

    st.subheader("😊 Positive Keywords")

    st.dataframe(
        pd.DataFrame(
            top,
            columns=["Word", "Count"]
        )
    )


# ---------------------------------------
# Negative Keywords
# ---------------------------------------
def negative_keywords(filtered_df):

    negative = filtered_df[
        filtered_df["Sentiment"] == "Negative"
    ]

    text = " ".join(negative["Review"])

    words = clean_text(text)

    counts = Counter(words)

    top = counts.most_common(10)

    st.subheader("😞 Negative Keywords")

    st.dataframe(
        pd.DataFrame(
            top,
            columns=["Word", "Count"]
        )
    )