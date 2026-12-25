import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# Load the cleaned email dataset
df = pd.read_csv("dataset/cleaned_emails.csv")

# Get the email text
emails = df["text"].fillna("")

# Create the TF-IDF vectorizer
vectorizer = TfidfVectorizer(
    max_features=3000,
    stop_words="english"
)

# Convert email text into numerical features
tfidf_matrix = vectorizer.fit_transform(emails)

# Display the results
print("TF-IDF IMPLEMENTATION")
print("=====================")

print("Total emails:", len(emails))
print("TF-IDF matrix shape:", tfidf_matrix.shape)

print("\nFirst 20 vocabulary words:")
print(vectorizer.get_feature_names_out()[:20])

print("\nFirst email numerical representation:")
print(tfidf_matrix[0].toarray())

print("\nTF-IDF implementation completed!")