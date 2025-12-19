from textblob import TextBlob

def analyze_complaint(text):
    text_lower = text.lower()

    polarity = TextBlob(text).sentiment.polarity
    if polarity < -0.3:
        sentiment = "Negative"
        urgency = "High"
    elif polarity < 0.1:
        sentiment = "Neutral"
        urgency = "Medium"
    else:
        sentiment = "Positive"
        urgency = "Low"

    if "speed post" in text_lower or "delivery" in text_lower or "parcel" in text_lower:
        category = "Delivery Issue"
    elif "tracking" in text_lower:
        category = "Tracking Issue"
    elif "charge" in text_lower or "fee" in text_lower:
        category = "Billing Issue"
    elif "staff" in text_lower or "post office" in text_lower:
        category = "Service Issue"
    else:
        category = "General Complaint"

    response = (
        f"Your complaint regarding {category.lower()} has been received. "
        "India Post will resolve it at the earliest."
    )

    return sentiment, urgency, category, response
