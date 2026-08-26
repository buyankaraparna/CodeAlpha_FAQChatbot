# CodeAlpha FAQ Chatbot

A simple FAQ chatbot built with Python, NLTK, and scikit-learn as part of the CodeAlpha Artificial Intelligence Internship (Task 2).

## Features
- Preprocesses text using NLTK (tokenization, stopword removal)
- Matches user questions to the closest FAQ using TF-IDF and cosine similarity
- Displays the best matching answer, or a fallback message if no good match is found
- Simple chat interface built with Streamlit

## Tech Stack
- Python
- Streamlit
- NLTK
- scikit-learn (TF-IDF, cosine similarity)

## How to Run
1. Clone this repository
2. Create and activate a virtual environment
3. Install dependencies:
4. Run the app:

## Project Structure
- `app.py` — main Streamlit app with matching logic
- `faqs.py` — FAQ dataset (questions and answers)
- `requirements.txt` — Python dependencies

## Internship
This project was built as part of the CodeAlpha AI Internship.