import joblib
import uuid
from flask import Flask, render_template, request, redirect, url_for, session
import os
from database import (
    initialize_database,
    get_detection_history,
    save_detection,
    clear_detection_history,
    get_history_statistics
    
)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")
# Initialize the detection history database
initialize_database()

def get_visitor_id():
    """Create or retrieve a unique ID for each visitor."""

    if "visitor_id" not in session:
        session["visitor_id"] = str(uuid.uuid4())

    return session["visitor_id"]

# Load the trained Logistic Regression model and TF-IDF vectorizer
model = joblib.load("model/logistic_regression_model.pkl")
vectorizer = joblib.load("model/logistic_regression_vectorizer.pkl")


# Home page
@app.route("/")
def home():
    visitor_id = get_visitor_id()

    records = get_detection_history(visitor_id)
    statistics = get_history_statistics(visitor_id)

    return render_template(
        "index.html",
        history=records,
        statistics=statistics,
        active_section="home"
    )

# Detection history page
@app.route("/history")
def history():
    visitor_id = get_visitor_id()

    records = get_detection_history(visitor_id)
    statistics = get_history_statistics(visitor_id)

    return render_template(
        "index.html",
        history=records,
        statistics=statistics,
        active_section="history"
    )

# Clear all detection history
@app.route("/clear-history", methods=["POST"])
def clear_history():
    visitor_id = get_visitor_id()

    clear_detection_history(visitor_id)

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

        # Save the detection result for the current visitor
        visitor_id = get_visitor_id()

        save_detection(email_text, result, visitor_id)

        statistics = get_history_statistics(visitor_id)

        return render_template(
            "index.html",
            prediction=result,
            email_text=email_text,
            history=get_detection_history(visitor_id),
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