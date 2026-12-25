import joblib
import os
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# 1. Load the cleaned dataset
df = pd.read_csv("dataset/cleaned_emails.csv")

X = df["text"].fillna("")
y = df["label"]

# 2. Split the dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 3. Convert email text into TF-IDF features
vectorizer = TfidfVectorizer(
    max_features=3000,
    stop_words="english"
)

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# 4. Create and train the Logistic Regression model
model = LogisticRegression(max_iter=1000)
model.fit(X_train_tfidf, y_train)

# 5. Make predictions
y_pred = model.predict(X_test_tfidf)

# 6. Evaluate the model
print("\nLOGISTIC REGRESSION MODEL RESULTS")
print("---------------------------------")

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred, pos_label="spam"))
print("Recall:", recall_score(y_test, y_pred, pos_label="spam"))
print("F1-Score:", f1_score(y_test, y_pred, pos_label="spam"))

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    labels=["ham", "spam"],
    target_names=["Not Spam", "Spam"]
))

print("Confusion Matrix:")
print(confusion_matrix(
    y_test,
    y_pred,
    labels=["ham", "spam"]
))

print("\nModel training and evaluation completed.")

# 7. Save the trained model and vectorizer
os.makedirs("model", exist_ok=True)

joblib.dump(model, "model/logistic_regression_model.pkl")
joblib.dump(vectorizer, "model/logistic_regression_vectorizer.pkl")

print("\nLogistic Regression model and vectorizer saved successfully.")