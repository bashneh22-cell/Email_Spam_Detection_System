import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

df = pd.read_csv("dataset/cleaned_emails.csv")

emails = df["text"].fillna("")

vectorizer = TfidfVectorizer(
    max_features=3000,
    stop_words="english"
)

tfidf_matrix = vectorizer.fit_transform(emails)

# Convert the first email into a readable table
first_email = tfidf_matrix[0].toarray()[0]

features = vectorizer.get_feature_names_out()

results = pd.DataFrame({
    "Word": features,
    "TF-IDF Score": first_email
})

# Display only words with non-zero scores
results = results[results["TF-IDF Score"] > 0]

results = results.sort_values(
    by="TF-IDF Score",
    ascending=False
)

print("FIRST EMAIL:")
print(emails.iloc[0][:300])

print("\nIMPORTANT WORDS AND THEIR TF-IDF SCORES:")
print(results.head(15).to_string(index=False))

print("\nTotal words with non-zero scores:", len(results))