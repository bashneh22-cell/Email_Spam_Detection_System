import pandas as pd

df = pd.read_csv("dataset/processed_emails.csv")

print("UNIQUE EMAIL CHECK")
print("==================")

print("Original records:", len(df))

unique_df = df.drop_duplicates(
    subset=["text", "label"]
)

print("Unique records:", len(unique_df))
print("Records removed:", len(df) - len(unique_df))

print("\nLabel distribution after removing duplicates:")
print(unique_df["label"].value_counts())

print("\nCheck completed!")