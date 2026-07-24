from wordcloud import WordCloud
from collections import Counter
from nltk.corpus import stopwords
import matplotlib.pyplot as plt
import re
import streamlit as st
import pandas as pd
import plotly.express as px

from ai.summary import generate_summary

from analytics.analytics import (
    create_wordcloud,
    keyword_chart,
    positive_keywords,
    negative_keywords
)
# -----------------------------------
# Page Configuration
# -----------------------------------
st.set_page_config(
    page_title="Google Reviews Dashboard",
    page_icon="⭐",
    layout="wide"
)

# -----------------------------------
# Load Data
# -----------------------------------
df = pd.read_csv("data/sentiment_results.csv")

restaurant_name = "McDonald's Johar Town"

# -----------------------------------
# Sidebar
# -----------------------------------
st.sidebar.title("📊 Dashboard")

st.sidebar.markdown("---")

st.sidebar.write("Restaurant")

st.sidebar.success(restaurant_name)

st.sidebar.markdown("---")

st.sidebar.write("Total Reviews")

st.sidebar.info(len(df))

st.sidebar.markdown("---")

st.sidebar.header("🔎 Filters")

# Search Box
search = st.sidebar.text_input(
    "Search Reviews",
    placeholder="e.g. breakfast, service"
)

# Sentiment Filter
selected_sentiment = st.sidebar.selectbox(
    "Select Sentiment",
    [
        "All",
        "Positive",
        "Neutral",
        "Negative"
    ]
)

# -----------------------------------
# Apply Filters
# -----------------------------------
filtered_df = df.copy()

# Search Filter
if search:

    filtered_df = filtered_df[
        filtered_df["Review"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

# Sentiment Filter
if selected_sentiment != "All":

    filtered_df = filtered_df[
        filtered_df["Sentiment"] == selected_sentiment
    ]

# No Results
if filtered_df.empty:

    st.warning("⚠ No reviews found.")

    st.stop()

# -----------------------------------
# Header
# -----------------------------------
st.title("⭐ Google Reviews Sentiment Dashboard")

st.markdown(f"### 🍔 Restaurant: **{restaurant_name}**")

st.markdown(f"**Total Reviews:** {len(df)}")

st.info(f"Showing **{len(filtered_df)}** review(s)")

# -----------------------------------
# Metrics
# -----------------------------------
positive = (
    filtered_df["Sentiment"] == "Positive"
).sum()

negative = (
    filtered_df["Sentiment"] == "Negative"
).sum()

neutral = (
    filtered_df["Sentiment"] == "Neutral"
).sum()

total = len(filtered_df)

positive_pct = round((positive / total) * 100, 1)

negative_pct = round((negative / total) * 100, 1)

neutral_pct = round((neutral / total) * 100, 1)

col1, col2, col3 = st.columns(3)

col1.metric("🟢 Positive", f"{positive_pct}%")

col2.metric("🟡 Neutral", f"{neutral_pct}%")

col3.metric("🔴 Negative", f"{negative_pct}%")

st.divider()

# -----------------------------------
# Charts
# -----------------------------------
chart_data = (
    filtered_df["Sentiment"]
    .value_counts()
    .reset_index()
)

chart_data.columns = [
    "Sentiment",
    "Count"
]

pie = px.pie(
    chart_data,
    names="Sentiment",
    values="Count",
    hole=0.4,
    title="Customer Sentiment Distribution"
)

st.plotly_chart(
    pie,
    use_container_width=True
)

bar = px.bar(
    chart_data,
    x="Sentiment",
    y="Count",
    title="Review Count"
)

st.plotly_chart(
    bar,
    use_container_width=True
)

# -----------------------------------
# Reviews
# -----------------------------------
st.header("📝 Customer Reviews")

with st.expander(
    "🟢 Positive Reviews",
    expanded=True
):

    st.dataframe(
        filtered_df[
            filtered_df["Sentiment"] == "Positive"
        ]
    )

with st.expander(
    "🟡 Neutral Reviews"
):

    st.dataframe(
        filtered_df[
            filtered_df["Sentiment"] == "Neutral"
        ]
    )

with st.expander(
    "🔴 Negative Reviews"
):

    st.dataframe(
        filtered_df[
            filtered_df["Sentiment"] == "Negative"
        ]
    )

# -----------------------------------
# Download Button
# -----------------------------------
csv = filtered_df.to_csv(index=False)

st.divider()

st.header("📊 Text Analytics")

create_wordcloud(filtered_df)

keyword_chart(filtered_df)

positive_keywords(filtered_df)

negative_keywords(filtered_df)

st.divider()

generate_summary(filtered_df)

st.download_button(
    "⬇ Download Filtered Results",
    csv,
    "sentiment_results.csv",
    "text/csv"
)

# -----------------------------------
# Footer
# -----------------------------------
st.markdown("---")

st.caption(
    "Developed using Playwright • Pandas • Ollama • Streamlit"
)