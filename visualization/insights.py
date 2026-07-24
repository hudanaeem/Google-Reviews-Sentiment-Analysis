import pandas as pd
import matplotlib.pyplot as plt

# Load sentiment analysis results
df = pd.read_csv("data/sentiment_results.csv")

print(df.head())

# Count sentiments
sentiment_counts = df["Sentiment"].value_counts()

print("\nSentiment Counts:")
print(sentiment_counts)

# Percentages
percentages = (
    df["Sentiment"]
    .value_counts(normalize=True)
    * 100
)

print("\nSentiment Percentages:")
print(percentages)

# Bar Chart
sentiment_counts.plot(kind="bar")

plt.title("Sentiment Distribution")

plt.xlabel("Sentiment")

plt.ylabel("Number of Reviews")

plt.show()

# Pie Chart
plt.figure(figsize=(6,6))

sentiment_counts.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")

plt.title("Sentiment Percentage")

plt.show()

# Separate reviews
positive_reviews = df[
    df["Sentiment"] == "Positive"
]

negative_reviews = df[
    df["Sentiment"] == "Negative"
]

neutral_reviews = df[
    df["Sentiment"] == "Neutral"
]

print("\nPositive Reviews")
print(positive_reviews["Review"])

print("\nNegative Reviews")
print(negative_reviews["Review"])

print("\nNeutral Reviews")
print(neutral_reviews["Review"])

# Business Summary
print("\nBusiness Summary")
print("-" * 30)

print(f"Total Reviews: {len(df)}")
print(f"Positive Reviews: {len(positive_reviews)}")
print(f"Negative Reviews: {len(negative_reviews)}")
print(f"Neutral Reviews: {len(neutral_reviews)}")