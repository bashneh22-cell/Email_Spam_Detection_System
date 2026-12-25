import pandas as pd

df = pd.read_csv("dataset/processed_emails.csv")

missing_body = df[df["body"].isna()]

print("REMAINING EMPTY BODY INVESTIGATION")
print("==================================")

print(f"Total records: {len(missing_body)}")

print("\nBreakdown by label:")
print(missing_body["label"].value_counts())

print("\nSample records:")

for _, row in missing_body.head(10).iterrows():
    print("\nLabel:", row["label"])
    print("Subject:", row["subject"])
    print("Combined text:", row["text"][:250])

print("\nInvestigation completed!")