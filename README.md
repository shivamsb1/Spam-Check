# SpamCheck: Email/SMS Spam Classifier

Paste a message and find out whether it is likely spam. Built with Django, scikit-learn (TF-IDF and Multinomial Naive Bayes) and joblib.

## Features
- Spam or not-spam verdict with a spam score
- Shows the terms that pushed a message towards spam
- Model performance page with a confusion matrix
- JSON API
- Light, professional UI with Lucide icons
- Messages are not saved by the app

## Tech stack
- **Backend:** Python, Django
- **Machine learning:** scikit-learn, joblib
- **Frontend:** HTML, CSS, Lucide icons

## Model performance
Tested on 1,032 unseen SMS messages:

| Metric | Score |
|---|---|
| Accuracy | 98.4% |
| Spam precision | 97.5% |
| Spam recall | 89.8% |

## Getting started
Requires Python 3.10 or later.

```bash
git clone https://github.com/<your-username>/spamcheck.git
cd spamcheck
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python train.py                # trains and saves the model
python manage.py runserver
```

Open http://127.0.0.1:8000. To run the tests (after training):

```bash
python manage.py test
```

## API
```bash
curl -X POST http://127.0.0.1:8000/api/classify/ \
  -H "Content-Type: application/json" \
  -d '{"message": "You won a free prize"}'
```

## Project structure
```
config/        Django settings and URLs
classifier/    model loading, views, templates, tests
data/          training dataset
model/         saved model (created by train.py)
static/        CSS
train.py       training script
```

## Dataset
SMS Spam Collection by Almeida and Hidalgo, from the UCI Machine Learning Repository (CC BY 4.0).

## Limitations
- Trained on older English SMS, so results on emails, other languages and newer scams are less reliable.
- Load only model files you trained yourself.
- Before deploying, set `DJANGO_DEBUG=0` and a secret key, serve static files, use HTTPS and add rate limiting.
