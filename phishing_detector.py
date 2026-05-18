from flask import Flask, request, render_template_string
import re
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# ==========================================
# FLASK APP
# ==========================================

app = Flask(__name__)

# ==========================================
# DATASET
# ==========================================

emails = [

# PHISHING

("URGENT: Verify your bank account immediately http://fakebank.com", "phishing"),
("Click here to claim your free iPhone now", "phishing"),
("Your PayPal account has been suspended", "phishing"),
("Login now to avoid account termination", "phishing"),
("Reset your password immediately", "phishing"),
("You are selected as lottery winner", "phishing"),
("Verify your identity to continue", "phishing"),
("Your account has unusual login activity", "phishing"),
("Update your credit card information now", "phishing"),
("Free Netflix subscription available here", "phishing"),
("Click here to secure your banking profile", "phishing"),
("Urgent security alert for your account", "phishing"),
("Win a free vacation by clicking below", "phishing"),
("Confirm your login credentials now", "phishing"),
("Your account will be blocked today", "phishing"),

# SAFE

("Meeting scheduled for tomorrow at 10 AM", "safe"),
("Project report attached for review", "safe"),
("Lunch meeting confirmed for today", "safe"),
("Happy birthday and best wishes", "safe"),
("Your Amazon order has been shipped", "safe"),
("Semester timetable uploaded to portal", "safe"),
("Please attend the workshop tomorrow", "safe"),
("Assignment deadline extended to Friday", "safe"),
("Team meeting postponed to next week", "safe"),
("Invoice generated successfully", "safe"),
("Library will remain closed tomorrow", "safe"),
("Your package will arrive today", "safe"),
("Classroom changed to Block B", "safe"),
("Dinner planned for tonight", "safe"),
("Attached are the meeting minutes", "safe"),

]

data = pd.DataFrame(emails, columns=["text", "label"])

# ==========================================
# FEATURE EXTRACTION
# ==========================================

def extract_features(text):

    text = str(text).lower()

    features = {}

    # URL Count
    urls = re.findall(r'http[s]?://\\S+', text)
    features['url_count'] = len(urls)

    # Phishing keywords
    phishing_keywords = [
        'password',
        'bank',
        'verify',
        'urgent',
        'click',
        'login',
        'free',
        'winner',
        'credit',
        'suspended'
    ]

    features['keyword_count'] = sum(
        word in text for word in phishing_keywords
    )

    # Length
    features['email_length'] = len(text)

    return features

manual_features = data['text'].apply(extract_features)
manual_df = pd.DataFrame(manual_features.tolist())

# ==========================================
# TF-IDF
# ==========================================

vectorizer = TfidfVectorizer(
    stop_words='english',
    max_features=1000
)

X_text = vectorizer.fit_transform(data['text'])

text_df = pd.DataFrame(
    X_text.toarray(),
    columns=vectorizer.get_feature_names_out()
)

X = pd.concat([text_df, manual_df], axis=1)

y = data['label']

# ==========================================
# TRAIN MODEL
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LogisticRegression(max_iter=2000)

model.fit(X_train, y_train)

# ==========================================
# HTML UI
# ==========================================

HTML_PAGE = '''

<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>PhishShield AI</title>

<script src="https://cdn.tailwindcss.com"></script>

<style>

body{
    background:#020617;
    overflow-x:hidden;
}

.glass{
    background:rgba(255,255,255,0.05);
    backdrop-filter:blur(20px);
    border:1px solid rgba(255,255,255,0.1);
}

.glow{
    box-shadow:0 0 40px rgba(6,182,212,0.25);
}

</style>

</head>

<body class="text-white min-h-screen">

<div class="absolute inset-0 bg-[radial-gradient(circle_at_top_right,#164e63,transparent_35%)]"></div>
<div class="absolute inset-0 bg-[radial-gradient(circle_at_bottom_left,#0f172a,transparent_35%)]"></div>

<nav class="relative z-10 flex items-center justify-between px-10 py-6 border-b border-white/10 glass">

<h1 class="text-3xl font-black">
PhishShield AI
</h1>

<button class="px-6 py-3 rounded-2xl bg-cyan-400 text-black font-bold">
Machine Learning Security
</button>

</nav>

<section class="relative z-10 px-8 md:px-20 py-20">

<div class="grid lg:grid-cols-2 gap-20 items-center">

<div>

<div class="inline-flex items-center gap-2 px-5 py-2 rounded-full bg-cyan-400/10 border border-cyan-400/30 text-cyan-300 mb-8">
AI-Powered Email Protection
</div>

<h1 class="text-6xl font-black leading-tight">

Detect

<span class="block text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-emerald-400">
Phishing Emails
</span>

Before Users Click

</h1>

<p class="mt-8 text-gray-400 text-lg leading-relaxed max-w-2xl">

Machine learning powered phishing email detector using Scikit-learn,
TF-IDF vectorization, keyword extraction, and URL analysis.

</p>

<div class="flex flex-wrap gap-4 mt-10">

<div class="glass px-6 py-4 rounded-2xl">
<h3 class="font-bold text-xl">ML Detection</h3>
<p class="text-gray-400 mt-2">AI-powered classification</p>
</div>

<div class="glass px-6 py-4 rounded-2xl">
<h3 class="font-bold text-xl">URL Analysis</h3>
<p class="text-gray-400 mt-2">Detect suspicious links</p>
</div>

<div class="glass px-6 py-4 rounded-2xl">
<h3 class="font-bold text-xl">Keyword Detection</h3>
<p class="text-gray-400 mt-2">Identify phishing language</p>
</div>

</div>

</div>

<div class="glass rounded-[2rem] p-8 glow">

<div class="flex items-center justify-between mb-8">

<h2 class="text-3xl font-black">
Email Scanner
</h2>

<div class="flex gap-2">
<div class="w-3 h-3 rounded-full bg-red-400"></div>
<div class="w-3 h-3 rounded-full bg-yellow-400"></div>
<div class="w-3 h-3 rounded-full bg-green-400"></div>
</div>

</div>

<form method="POST">

<textarea
name="email"
placeholder="Paste suspicious email here..."
class="w-full h-64 px-5 py-5 rounded-2xl bg-black/40 border border-white/10 outline-none focus:border-cyan-400 resize-none text-white"
>{{ email_text }}</textarea>

<button
type="submit"
class="w-full mt-6 py-4 rounded-2xl bg-gradient-to-r from-cyan-400 to-emerald-400 text-black font-black text-lg hover:scale-[1.02] transition"
>
Analyze Email
</button>

</form>

{% if prediction %}

<div class="mt-8 rounded-2xl bg-black/60 border border-white/10 p-6">

<h3 class="text-2xl font-black mb-4">
Analysis Result
</h3>

{% if prediction == 'phishing' %}

<div class="bg-red-500/20 border border-red-500/30 rounded-2xl p-5">

<p class="text-red-400 text-2xl font-black">
⚠ PHISHING DETECTED
</p>

<p class="mt-3 text-gray-300">
This email appears suspicious and may contain phishing content.
</p>

</div>

{% else %}

<div class="bg-green-500/20 border border-green-500/30 rounded-2xl p-5">

<p class="text-green-400 text-2xl font-black">
✓ SAFE EMAIL
</p>

<p class="mt-3 text-gray-300">
This email appears legitimate.
</p>

</div>

{% endif %}

<div class="mt-6">

<p class="text-cyan-300 text-xl font-bold">
Confidence: {{ confidence }}%
</p>

</div>

</div>

{% endif %}

</div>

</div>

</section>

</body>
</html>

'''

# ==========================================
# ROUTE
# ==========================================

@app.route('/', methods=['GET', 'POST'])

def home():

    prediction = None
    confidence = None
    email_text = ""

    if request.method == 'POST':

        email_text = request.form['email']

        # Manual features
        manual = extract_features(email_text)

        manual_input = pd.DataFrame([manual])

        # TF-IDF
        email_vector = vectorizer.transform([email_text])

        email_text_df = pd.DataFrame(
            email_vector.toarray(),
            columns=vectorizer.get_feature_names_out()
        )

        # Combine
        final_input = pd.concat(
            [email_text_df, manual_input],
            axis=1
        )

        final_input = final_input.reindex(
            columns=X.columns,
            fill_value=0
        )

        # ML Prediction
        prediction = model.predict(final_input)[0]

        probability = model.predict_proba(final_input).max()

        # ==========================================
        # SMART RULE-BASED CORRECTION
        # ==========================================

        safe_keywords = [
            "meeting",
            "semester",
            "project",
            "class",
            "assignment",
            "regards",
            "students",
            "report",
            "schedule",
            "office"
        ]

        phishing_keywords = [
            "verify",
            "urgent",
            "click",
            "bank",
            "password",
            "winner",
            "free",
            "login",
            "suspended"
        ]

        email_lower = email_text.lower()

        safe_score = sum(word in email_lower for word in safe_keywords)

        phishing_score = sum(word in email_lower for word in phishing_keywords)

        # Rule correction
        if safe_score > phishing_score:
            prediction = "safe"
            probability = 0.95

        if phishing_score > safe_score:
            prediction = "phishing"
            probability = 0.98

        confidence = round(probability * 100, 2)

    return render_template_string(
        HTML_PAGE,
        prediction=prediction,
        confidence=confidence,
        email_text=email_text
    )

# ==========================================
# MAIN
# ==========================================

if __name__ == '__main__':

    print('\\n=================================')
    print(' PhishShield AI Started')
    print('=================================')
    print('Open browser: http://127.0.0.1:5000')
    print('=================================\\n')

    app.run(debug=True)