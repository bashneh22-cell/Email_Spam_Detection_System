import pandas as pd
from pathlib import Path
from email import policy
from email.parser import BytesParser

df = pd.read_csv("dataset/processed_emails.csv")

dataset_folder = Path("dataset")

print("DATASET INVESTIGATION")
print("=====================")

print("\n1. Emails with missing bodies:")
missing = df[df["body"].isna()]

print(f"Total: {len(missing)}")

print("\n2. Checking original email formats:")

checked = 0

for folder in dataset_folder.iterdir():
    if not folder.is_dir():
        continue

    for file_path in folder.rglob("*"):
        if not file_path.is_file() or file_path.name == "cmds":
            continue

        try:
            with open(file_path, "rb") as file:
                message = BytesParser(
                    policy=policy.default
                ).parse(file)

            if not str(message.get("Subject", "")).strip():
                continue

            if checked >= 5:
                break

            print(f"\nFile: {file_path.name}")
            print(f"Content type: {message.get_content_type()}")
            print(f"Multipart: {message.is_multipart()}")

            checked += 1

        except Exception:
            continue

    if checked >= 5:
        break

print("\n3. Duplicate label investigation:")

duplicate_text = df[
    df.duplicated(subset=["text"], keep=False)
]

if len(duplicate_text):
    print(
        duplicate_text.groupby("text")["label"]
        .nunique()
        .value_counts()
        .sort_index()
    )
else:
    print("No duplicate text records found.")

print("\nInvestigation completed!")