import pandas as pd

df = pd.read_csv("dataset/cleaned_emails.csv")

print("CLEANED DATASET VERIFICATION")
print("============================")

print("\nDataset shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated(subset=["text", "label"]).sum())

print("\nLabel distribution:")
print(df["label"].value_counts())

print("\nAvailable columns:")
print(df.columns.tolist())

print("\nVerification completed!")