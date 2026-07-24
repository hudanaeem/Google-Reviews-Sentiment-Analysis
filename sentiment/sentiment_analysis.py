import pandas as pd
import ollama

# Load cleaned reviews
df = pd.read_csv("data/clean_reviews.csv")

# Store results
sentiments = []
reasons = []

# Analyze first 5 reviews (for testing)
for review in df["Review"].head(5):

    prompt = f"""
    Analyze the following customer review.

    Review: {review}

    Return ONLY in this format:
    Sentiment: Positive/Negative/Neutral
    Reason: one short sentence
    """

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    result = response["message"]["content"]

    print("\nReview:", review)
    print(result)

    # Extract sentiment
    sentiment = "Unknown"
    reason = ""

    for line in result.split("\n"):
        if line.lower().startswith("sentiment:"):
            sentiment = line.split(":", 1)[1].strip()
        elif line.lower().startswith("reason:"):
            reason = line.split(":", 1)[1].strip()

    sentiments.append(sentiment)
    reasons.append(reason)

# Create result dataframe
result_df = pd.DataFrame({
    "Review": df["Review"].head(5),
    "Sentiment": sentiments,
    "Reason": reasons
})

# Save results
result_df.to_csv(
    "data/sentiment_results.csv",
    index=False
)

print("\nSentiment analysis completed!")
print(result_df)