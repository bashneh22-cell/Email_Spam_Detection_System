# Email Spam Detection System Using Machine Learning

## 1. Project Overview

The Email Spam Detection System is a web-based application developed using Machine Learning to identify whether an email message is SPAM or NOT SPAM.

The system uses Natural Language Processing (NLP) and TF-IDF feature extraction to process email text before classifying it with a trained Logistic Regression model.

## 2. Project Objectives

The main objectives are to:

1. Develop a web-based email spam detection application.
2. Apply Machine Learning techniques to classify email messages.
3. Extract relevant features from email text using TF-IDF.
4. Display clear classification results to users.
5. Store previous detection records for future reference.

## 3. Key Features

- Email text input.
- Automatic spam classification.
- SPAM and NOT SPAM prediction results.
- Detection history.
- Simple and user-friendly interface.
- Database storage using SQLite.

## 4. Technologies Used

- **Programming Language:** Python
- **Machine Learning:** Scikit-learn
- **Web Framework:** Flask
- **Data Processing:** Pandas and NumPy
- **Feature Extraction:** TF-IDF
- **Database:** SQLite
- **Frontend:** HTML, CSS and JavaScript
- **Development Environment:** Visual Studio Code

## 5. Machine Learning Model

The system uses Logistic Regression as its selected classification model.

The model was trained and evaluated using the SpamAssassin public email corpus.

The dataset was cleaned and processed before extracting features using TF-IDF.

## 6. Project Structure

```text
Email_Spam_Detection_System/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
│
├── model/
│   ├── logistic_regression_model.pkl
│   ├── logistic_regression_vectorizer.pkl
│   ├── naive_bayes_model.pkl
│   └── naive_bayes_vectorizer.pkl
│
├── static/
│   ├── css/
│   ├── js/
│   └── images
│
└── templates/
    └── index.html
```

## 7. Installation and Setup

### Requirements

- Python 3
- Git
- A web browser

### Clone the Repository

```bash
git clone https://github.com/bashneh22-cell/Email_Spam_Detection_System.git
```

### Navigate into the Project Folder

```bash
cd Email_Spam_Detection_System
```

### Install Dependencies

```bash
pip install flask numpy pandas scikit-learn joblib
```

### Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 8. Dataset

The project uses the SpamAssassin public email corpus for training and evaluating the Machine Learning models.

The original dataset is excluded from this GitHub repository to reduce its size.

## 9. Project Author

**Author:** Bashir Abubakar Hassan

**Department:** Computer Science

**Institution:** Kano State Polytechnic, Kano.

## 10. Project Supervisor

Mal. Aminu Baffa Ibrahim