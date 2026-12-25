import pandas as pd

df = pd.read_csv("dataset/processed_emails.csv")

print("DUPLICATE EMAIL INVESTIGATION")
print("============================")

# Count exact duplicate records
duplicates = df[df.duplicated(subset=["text", "label"], keep=False)]

print("\nTotal records involved in duplicates:", len(duplicates))

# Check whether identical text has conflicting labels
label_conflicts = (
    df.groupby("text")["label"]
    .nunique()
)

conflicts = label_conflicts[label_conflicts > 1]

print("\nNumber of texts with conflicting labels:", len(conflicts))

if len(conflicts) > 0:
    print("\nExamples of conflicting records:")

    for email_text in conflicts.index[:5]:
        print("\nEmail text:", email_text[:200])

        print(
            df[df["text"] == email_text][["text", "label"]]
        )
else:
    print("\nNo conflicting labels found.")

print("\nInvestigation completed!")