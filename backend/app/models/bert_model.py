from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment"
)

def analyze_sentiment_bert(text: str):
    result = classifier(text)[0]

    label = result["label"]

    # Convert labels
    if label == "LABEL_2":
        sentiment = "positive"
    elif label == "LABEL_0":
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return {
        "label": sentiment,
        "confidence": result["score"]
    }