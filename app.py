import streamlit as st
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from faqs import faqs

# ---- Preprocessing setup ----
stop_words = set(stopwords.words('english'))

def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    tokens = word_tokenize(text)
    tokens = [word for word in tokens if word not in stop_words]
    return " ".join(tokens)

# ---- Prepare FAQ data ----
questions = list(faqs.keys())
answers = list(faqs.values())
processed_questions = [preprocess(q) for q in questions]

# ---- Build TF-IDF vectorizer on FAQ questions ----
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(processed_questions)

# ---- Matching function ----
def get_best_answer(user_question, threshold=0.3):
    processed_input = preprocess(user_question)
    input_vector = vectorizer.transform([processed_input])

    similarities = cosine_similarity(input_vector, question_vectors)
    best_match_index = similarities.argmax()
    best_score = similarities[0][best_match_index]

    if best_score < threshold:
        return "Sorry, I couldn't find a relevant answer to your question. Could you rephrase it?"
    return answers[best_match_index]

# ---- Streamlit UI ----
st.set_page_config(page_title="FAQ Chatbot", page_icon="🤖")
st.title("🤖 FAQ Chatbot")
st.write("Ask me a question and I'll try to find the best answer from our FAQ database.")

user_input = st.text_input("Type your question here:")

if user_input:
    answer = get_best_answer(user_input)
    st.markdown(f"**Answer:** {answer}")