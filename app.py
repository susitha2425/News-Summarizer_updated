from flask import Flask, render_template, request
from config import SECRET_KEY
from database import init_db, save_to_db, get_history

from services.summarizer import summarize_text
from services.translator import translate_text
from services.sentiment import analyze_sentiment
from services.category import detect_category
from services.keywords import extract_keywords
from services.headline import generate_headline
from services.tts import text_to_speech

app = Flask(__name__)
app.config["SECRET_KEY"] = SECRET_KEY

init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        article = request.form["article"]
        language = request.form["language"]

        summary = summarize_text(article)
        translated = translate_text(summary, language)
        sentiment = analyze_sentiment(summary)
        category = detect_category(article)
        keywords = extract_keywords(article)
        headline = generate_headline(summary)
        audio = text_to_speech(summary)

        save_to_db(article, summary, translated, sentiment, category, keywords)

        return render_template(
            "result.html",
            summary=summary,
            translated=translated,
            sentiment=sentiment,
            category=category,
            keywords=keywords,
            headline=headline,
            audio=audio
        )

    return render_template("index.html")


@app.route("/history")
def history():
    data = get_history()
    return render_template("history.html", data=data)


if __name__ == "__main__":
    app.run(debug=True)