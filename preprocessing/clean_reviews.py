import pandas as pd

# Load dataset
df = pd.read_csv("data/reviews.csv")

print("Original Dataset")
print(df.head())

print("\nDataset Info")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

# Remove missing values
df.dropna(inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Remove leading/trailing spaces
df["Review"] = df["Review"].str.strip()

# Convert to lowercase
df["Review"] = df["Review"].str.lower()

# Remove multiple spaces
df["Review"] = df["Review"].str.replace(
    r"\s+",
    " ",
    regex=True
)

# Remove empty reviews
df = df[df["Review"] != ""]

print("\nClean Dataset")
print(df.head())

# Save cleaned data
df.to_csv(
    "data/clean_reviews.csv",
    index=False
)

print("\nClean dataset saved successfully!")