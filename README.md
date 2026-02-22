📰 AI News Analyzer

AI News Analyzer is a web-based application developed using Python and Flask that automatically summarizes news articles and translates them into different languages such as English and Tamil. The system also performs sentiment analysis, category detection, keyword extraction, headline generation, and text-to-speech conversion. All processed results are stored in an SQLite database and displayed through a modern web interface.

---

## 🚀 Features

- Abstractive News Summarization using Facebook BART Model
- Translation (English & Tamil)
- Sentiment Analysis (Positive / Negative / Neutral)
- News Category Detection (Sports, Politics, Business, Technology, Health)
- Keyword Extraction using NLP
- Automatic Headline Generation
- Text-to-Speech (Audio Summary)
- History Storage using SQLite Database
- Modern Animated Web Interface

---

## 🧠 How It Works

1. User enters a news article.
2. The system summarizes the article using a pre-trained transformer model.
3. The summary is translated into the selected language.
4. Sentiment analysis is performed on the summary.
5. The news category is detected.
6. Important keywords are extracted.
7. A headline is generated automatically.
8. The summary is converted into speech.
9. All results are saved in the database and displayed on the website.

---

## 🛠 Technologies Used

### Backend
- Python
- Flask

### AI / NLP
- HuggingFace Transformers
- Facebook BART Model
- Deep Translator
- TextBlob
- NLTK
- gTTS (Google Text-to-Speech)

### Database
- SQLite

### Frontend
- HTML
- CSS
- Bootstrap
- Animate.css

---

## 📂 Project Structure

news_summarizer_translator/
│
├── app.py
├── config.py
├── database.py
├── requirements.txt
│
├── models/
│   └── model_loader.py
│
├── services/
│   ├── summarizer.py
│   ├── translator.py
│   ├── sentiment.py
│   ├── category.py
│   ├── keywords.py
│   ├── headline.py
│   └── tts.py
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── result.html
│   └── history.html
│
└── static/
    ├── css/
    └── audio/

---

## ⚙ Installation

1. Download or clone the project.
2. Open terminal inside the project folder.
3. Install required packages:

pip install -r requirements.txt

4. Download NLTK resources (first time only):

import nltk
nltk.download('stopwords')
nltk.download('punkt')

5. Run the application:

python app.py

6. Open browser and visit:

http://127.0.0.1:5000

---

## 🎯 Project Type

- AI-Based Web Application
- NLP Final Year Project
- Transformer Model Implementation
