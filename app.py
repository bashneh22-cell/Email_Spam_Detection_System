import joblib
from flask import Flask, render_template, request, redirect, url_for
from database import (
    initialize_database,
    get_connection,
    get_detection_history,
    clear_detection_history,
    get_history_statistics
)

app = Flask(__name__)

# Initialize the detection history database
initialize_database()

# Load the trained Logistic Regression model and TF-IDF vectorizer
model = joblib.load("model/logistic_regression_model.pkl")
vectorizer = joblib.load("model/logistic_regression_vectorizer.pkl")


# Home page
@app.route("/")
def home():
    records = get_detection_history()
    statistics = get_history_statistics()

    return render_template(
        "index.html",
        history=records,
        statistics=statistics,
        active_section="home"
    )

# Detection history page
@app.route("/history")
def history():
    records = get_detection_history()
    statistics = get_history_statistics()

    return render_template(
        "index.html",
        history=records,
        statistics=statistics,
        active_section="history"
    )

# Clear all detection history
@app.route("/clear-history", methods=["POST"])
def clear_history():

    clear_detection_history()

    return redirect(url_for("home"))

# Email prediction route
@app.route("/predict", methods=["POST"])
def predict():
    email_text = request.form.get("email_text", "").strip()

    # Check for empty input
    if not email_text:
        return render_template(
    "index.html",
    error="Please enter an email message.",
    email_text=email_text,
    active_section="detector"
)

    # Check maximum message length
    if len(email_text) > 20000:
        return render_template(
    "index.html",
    error="Your email message is too long. Please enter a shorter message.",
    email_text=email_text,
    active_section="detector"
)


    try:
        # Convert email text into TF-IDF features
        email_vector = vectorizer.transform([email_text])

        # Predict the email category
        prediction = model.predict(email_vector)[0]

        if prediction == "spam":
            result = "SPAM"
        else:
            result = "NOT SPAM"

        # Save the detection result to the database
        connection = get_connection()

        connection.execute(
            """
            INSERT INTO detection_history (email_text, prediction)
            VALUES (?, ?)
            """,
            (email_text, result)
        )

        connection.commit()
        connection.close()

        statistics=get_history_statistics()

        return render_template(
            "index.html",
            prediction=result,
            email_text=email_text,
            history=get_detection_history(),
            statistics=statistics,
            active_section="detector"
        )

    except Exception:
        app.logger.exception("Email classification failed.")

        return render_template(
            "index.html",
            error="Sorry, an error occurred while analysing your email. Please try again.",
            email_text=email_text,
            active_section="detector"
        )

# Start the Flask application
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)