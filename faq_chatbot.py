import tkinter as tk
from tkinter import scrolledtext
import nltk
import string

from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download tokenizer (only first time)
import nltk

nltk.download('punkt')
nltk.download('punkt_tab')

# ---------------- FAQ Data ----------------

faq = {
    "What is Python?":
        "Python is a popular programming language.",

    "What is AI?":
        "Artificial Intelligence enables machines to think and learn.",

    "What is Machine Learning?":
        "Machine Learning is a branch of AI that learns from data.",

    "Who developed Python?":
        "Python was developed by Guido van Rossum.",

    "What is CodeAlpha?":
        "CodeAlpha provides internship programs and real-world projects.",

    "What is your name?":
        "I am a FAQ Chatbot.",

    "How are you?":
        "I am fine. Thank you!"
}

# ---------------- Preprocessing ----------------

def preprocess(text):
    text = text.lower()

    words = word_tokenize(text)

    words = [word for word in words if word not in string.punctuation]

    return " ".join(words)

questions = list(faq.keys())

clean_questions = [preprocess(q) for q in questions]

vectorizer = TfidfVectorizer()

question_vectors = vectorizer.fit_transform(clean_questions)

# ---------------- Chatbot Function ----------------

def chatbot():

    user_question = entry.get()

    if user_question == "":
        return

    clean_input = preprocess(user_question)

    input_vector = vectorizer.transform([clean_input])

    similarity = cosine_similarity(input_vector, question_vectors)

    index = similarity.argmax()

    score = similarity[0][index]

    chat.insert(tk.END, "You : " + user_question + "\n")

    if score > 0.3:
        answer = faq[questions[index]]
    else:
        answer = "Sorry, I don't understand your question."

    chat.insert(tk.END, "Bot : " + answer + "\n\n")

    entry.delete(0, tk.END)

# ---------------- GUI ----------------

window = tk.Tk()

window.title("FAQ Chatbot")

window.geometry("600x500")

chat = scrolledtext.ScrolledText(window, width=70, height=20)

chat.pack(pady=10)

entry = tk.Entry(window, width=60)

entry.pack(pady=5)

button = tk.Button(window,
                   text="Send",
                   command=chatbot)

button.pack()

window.mainloop()