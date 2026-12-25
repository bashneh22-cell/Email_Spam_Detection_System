import joblib

# 1. Load the saved models and vectorizers
naive_bayes_model = joblib.load(
    "model/naive_bayes_model.pkl"
)

naive_bayes_vectorizer = joblib.load(
    "model/naive_bayes_vectorizer.pkl"
)

logistic_model = joblib.load(
    "model/logistic_regression_model.pkl"
)

logistic_vectorizer = joblib.load(
    "model/logistic_regression_vectorizer.pkl"
)

# 2. Prepare new email examples
test_emails = [
    "Congratulations! You have won a free prize. Click here to claim your reward.",

    "Hello, please find attached the meeting schedule for tomorrow.",

    "URGENT! You have been selected to receive a cash reward. Claim now!",

    "Dear John, I will see you at the office meeting on Monday."
]

# 3. Test each email using both models
for number, email in enumerate(test_emails, start=1):

    print(f"\nEMAIL {number}")
    print("Message:", email)

    # Naive Bayes prediction
    nb_features = naive_bayes_vectorizer.transform([email])
    nb_prediction = naive_bayes_model.predict(nb_features)[0]

    # Logistic Regression prediction
    lr_features = logistic_vectorizer.transform([email])
    lr_prediction = logistic_model.predict(lr_features)[0]

    print("Naive Bayes Prediction:", nb_prediction.upper())
    print("Logistic Regression Prediction:", lr_prediction.upper())

print("\nSaved model testing completed successfully.")