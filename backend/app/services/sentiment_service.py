from app.models.vader_model import analyze_sentiment_vader
from app.models.bert_model import analyze_sentiment_bert

def get_final_sentiment(vader, bert):
    # If both agree → use it
    if vader == bert:
        return vader

    # If conflict → trust BERT more
    return bert


def analyze_comments(comments):
    results = []

    for comment in comments:
        vader = analyze_sentiment_vader(comment)["label"]
        bert = analyze_sentiment_bert(comment)["label"]

        final_sentiment = get_final_sentiment(vader, bert)

        results.append({
            "comment": comment,
            "sentiment": final_sentiment
        })

    return results