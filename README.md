# PhishShield AI – Machine Learning Phishing Email Detector

## Overview

PhishShield AI is a machine learning-powered phishing email detection system built using Python, Flask, and Scikit-learn.

The application analyzes suspicious emails using:
- TF-IDF text vectorization
- URL detection
- Keyword extraction
- Machine learning classification
- Rule-based intelligence

It classifies emails as:
- Phishing
- Safe

through an interactive professional web interface.

---

# Features

## Machine Learning Detection
- Scikit-learn based phishing classifier
- Logistic Regression model
- TF-IDF vectorization

## Email Analysis
- Detect suspicious URLs
- Detect phishing keywords
- Analyze email content patterns

## Smart Classification
- ML prediction engine
- Rule-based correction system
- Confidence scoring

## Professional Web Interface
- Cybersecurity-themed UI
- Responsive design
- Real-time phishing analysis
- Interactive dashboard

---

# Technologies Used

## Backend
- Python
- Flask
- Scikit-learn
- Pandas
- NumPy

## Machine Learning
- Logistic Regression
- TF-IDF Vectorizer
- NLP Feature Extraction

## Frontend
- HTML
- Tailwind CSS
- Jinja2 Templates

---

# Machine Learning Pipeline

```text
Email Input
     ↓
Feature Extraction
     ↓
TF-IDF Vectorization
     ↓
Logistic Regression Model
     ↓
Rule-Based Validation
     ↓
Final Prediction
```

---

# Project Structure

```text
project/
│
└── app.py
```

Single-file architecture containing:
- Flask server
- HTML frontend
- ML model
- Feature extraction
- Prediction engine

---

# Installation

## Install Dependencies

```bash
pip install flask pandas numpy scikit-learn
```

---

# Run Application

```bash
python app.py
```

---

# Open Browser

```text
http://127.0.0.1:5000
```

---

# Example Phishing Email

```text
URGENT: Your bank account has been suspended.

Verify immediately using the link below:

http://secure-bank-login.com
```

Expected Output:

```text
PHISHING DETECTED
Confidence: 98%
```

---

# Example Safe Email

```text
Dear Students,

The examination timetable for Semester 6 has been uploaded to the student portal.

Regards,
Administration Office
```

Expected Output:

```text
SAFE EMAIL
Confidence: 95%
```

---

# Key Features Extracted

The system extracts:

- URL count
- Suspicious phishing keywords
- Email length
- Text patterns
- NLP vector features

---

# Scikit-learn Components Used

## TF-IDF Vectorizer

```python
from sklearn.feature_extraction.text import TfidfVectorizer
```

Converts email text into numerical vectors.

---

## Logistic Regression

```python
from sklearn.linear_model import LogisticRegression
```

Used for phishing classification.

---

## Train/Test Split

```python
from sklearn.model_selection import train_test_split
```

Used for dataset training and evaluation.

---

# Expected Outcome

The model successfully:
- Detects phishing emails
- Identifies suspicious keywords
- Detects malicious URLs
- Classifies emails as Safe or Phishing
- Displays confidence scores

---

# Future Improvements

## AI Enhancements
- Random Forest
- XGBoost
- Deep Learning (LSTM/BERT)

## Security Features
- Email header analysis
- Attachment scanning
- Domain reputation checking
- SPF/DKIM/DMARC validation

## Deployment
- Docker support
- Cloud deployment
- Gmail integration
- Browser extension

---

# Security Notice

This project is intended for:
- Educational purposes
- Machine learning practice
- Cybersecurity learning
- Authorized security research

---

# Screenshots

## Dashboard Features
- Professional glassmorphism UI
- Real-time phishing analysis
- Confidence scoring
- ML-powered detection engine

---

# License

MIT License

---

# Author

Siddu  
Cybersecurity & AI Enthusiast
