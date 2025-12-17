from flask import Flask, render_template, request
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

app = Flask(__name__)
analyzer = SentimentIntensityAnalyzer()

# Emoji → text mapping
emoji_sentiment_map = {
    "😊": "happy",
    "😁": "very happy",
    "😃": "excited",
    "🙂": "good",
    "😐": "neutral",
    "😶": "okay",
    "😠": "angry",
    "😡": "very angry",
    "😢": "sad",
    "😭": "very sad",
    "😞": "disappointed",
    "❤️": "love",
    "💔": "heartbroken"
}

def is_only_emoji(text):
    return all(char in emoji_sentiment_map for char in text)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        user_input = request.form["text"].strip()

        # Convert emoji input to text
        if is_only_emoji(user_input):
            analyzed_text = " ".join(emoji_sentiment_map[ch] for ch in user_input)
        else:
            analyzed_text = user_input

        scores = analyzer.polarity_scores(analyzed_text)
        compound = scores["compound"]

        if compound >= 0.05:
            sentiment = "Positive"
            emoji = "😊"
        elif compound <= -0.05:
            sentiment = "Negative"
            emoji = "😠"
        else:
            sentiment = "Neutral"
            emoji = "😐"

        result = {
            "input": user_input,
            "sentiment": sentiment,
            "emoji": emoji,
            "positive": round(scores["pos"] * 100, 2),
            "neutral": round(scores["neu"] * 100, 2),
            "negative": round(scores["neg"] * 100, 2)
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
