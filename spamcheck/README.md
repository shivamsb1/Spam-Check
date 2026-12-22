# SpamCheck: Email/SMS Spam Classifier

Paste a message and see whether it is likely spam. Built with Django, scikit-learn (TF-IDF and Multinomial Naive Bayes) and joblib.

## Features
- Spam verdict with score and the terms that pushed towards spam
- Accuracy, precision, recall and confusion matrix page
- JSON API
- Light UI with Lucide icons; messages are not saved by the app

## Run locally (Python 3.10+)
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python train.py                # creates model/spam_model.joblib
python manage.py runserver
```
Open http://127.0.0.1:8000. After training, run tests with `python manage.py test`.

## API
```bash
curl -X POST http://127.0.0.1:8000/api/classify/ -H "Content-Type: application/json" -d '{"message": "You won a free prize"}'
```

## Dataset
`data/sms.tsv` is the SMS Spam Collection (Almeida and Hidalgo, UCI Machine Learning Repository, CC BY 4.0).

## Limitations
- The data is older English SMS, so results on emails, other languages and newer scams are less reliable. The reported accuracy applies to SMS only.
- Retrain with labelled email data (`label<TAB>text`, labels `ham` or `spam`) for email use.
- Load only model files you trained yourself, and retrain after upgrading scikit-learn.
- Before deployment: set `DJANGO_DEBUG=0` and a secret key, serve static files, use HTTPS and add rate limiting.
