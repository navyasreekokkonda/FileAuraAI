import joblib
import os
from pdfminer.high_level import extract_text

BASE_DIR = os.path.dirname(__file__)

model = joblib.load(os.path.join(BASE_DIR, "file_model.pkl"))
vectorizer = joblib.load(os.path.join(BASE_DIR, "vectorizer.pkl"))

def classify_file(file_path):

    if file_path.endswith(".pdf"):
        text = extract_text(file_path)

        X = vectorizer.transform([text])
        category = model.predict(X)[0]

        return category

    return "others"