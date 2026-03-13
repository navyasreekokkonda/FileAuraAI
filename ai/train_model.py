from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import joblib

texts = [
"resume software engineer python projects",
"invoice payment total amount bill",
"lecture notes machine learning study",
"bank account transaction credit debit",
"college assignment submission"
]

labels = [
"career",
"finance",
"study",
"finance",
"study"
]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

joblib.dump(model, "file_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("Model trained")