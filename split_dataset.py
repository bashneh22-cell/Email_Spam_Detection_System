import pandas as pd
from sklearn.model_selection import train_test_split

# Load the cleaned dataset
df = pd.read_csv("dataset/cleaned_emails.csv")

# Separate email text (X) and labels (y)
X = df["text"]
y = df["label"]

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Display the results
print("DATASET SPLITTING RESULTS")
print("=========================")

print("Total emails:", len(df))

print("\nTraining data:")
print("Emails:", len(X_train))
print("Ham:", (y_train == "ham").sum())
print("Spam:", (y_train == "spam").sum())

print("\nTesting data:")
print("Emails:", len(X_test))
print("Ham:", (y_test == "ham").sum())
print("Spam:", (y_test == "spam").sum())

print("\nTotal training and testing emails:",
      len(X_train) + len(X_test))

print("\nDataset splitting completed successfully!")