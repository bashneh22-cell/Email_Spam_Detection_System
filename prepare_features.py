import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

# Step 1: Load the cleaned dataset
df = pd.read_csv("dataset/cleaned_emails.csv")

# Step 2: Separate email text and labels
X = df["text"].fillna("")
y = df["label"]

# Step 3: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 4: Create the TF-IDF vectorizer
vectorizer = TfidfVectorizer(
    max_features=3000,
    stop_words="english"
)

# Step 5: Learn from training emails
X_train_tfidf = vectorizer.fit_transform(X_train)

# Step 6: Transform testing emails
X_test_tfidf = vectorizer.transform(X_test)

# Step 7: Display the results
print("TF-IDF FEATURE PREPARATION")
print("==========================")

print("\nTraining data:")
print("Emails:", X_train_tfidf.shape[0])
print("Features:", X_train_tfidf.shape[1])

print("\nTesting data:")
print("Emails:", X_test_tfidf.shape[0])
print("Features:", X_test_tfidf.shape[1])

print("\nTotal vocabulary features:",
      len(vectorizer.get_feature_names_out()))

print("\nFeature preparation completed successfully!")