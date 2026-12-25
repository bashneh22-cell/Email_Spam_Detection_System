import pandas as pd

file_path = "dataset/processed_emails.csv"

df = pd.read_csv(file_path)

print("DATASET QUALITY REPORT")
print("======================")

print("\nDataset shape:")
print(df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated(subset=["text", "label"]).sum())

print("\nLabel distribution:")
print(df["label"].value_counts())

print("\nSample email:")
print(df.iloc[0][["subject", "body", "label"]])

print("\nQuality check completed!")