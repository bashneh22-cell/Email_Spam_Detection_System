import pandas as pd

# Load the original processed dataset
df = pd.read_csv("dataset/processed_emails.csv")

# Remove exact duplicate email texts
clean_df = df.drop_duplicates(
    subset=["text", "label"]
).copy()

# Remove records without usable text or labels
clean_df = clean_df.dropna(subset=["text", "label"])

clean_df = clean_df[
    clean_df["text"].str.strip() != ""
]

# Save the cleaned dataset
clean_df.to_csv(
    "dataset/cleaned_emails.csv",
    index=False
)

print("DATASET CLEANING COMPLETED")
print("==========================")

print("Original records:", len(df))
print("Cleaned records:", len(clean_df))
print("Removed records:", len(df) - len(clean_df))

print("\nFinal label distribution:")
print(clean_df["label"].value_counts())

print("\nSaved as: dataset/cleaned_emails.csv")