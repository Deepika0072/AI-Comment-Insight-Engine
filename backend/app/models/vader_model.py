from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Initialize analyzer once (efficient)
analyzer = SentimentIntensityAnalyzer()

def analyze_sentiment_vader(text: str):
    scores = analyzer.polarity_scores(text)

    print("DEBUG:", text, scores)  # 👈 for debugging

    compound = scores["compound"]

    if compound >= 0.05:
        label = "positive"
    elif compound <= -0.05:
        label = "negative"
    else:
        label = "neutral"

    return {
        "label": label,
        "scores": scores
    }