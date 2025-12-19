import pandas as pd
from datetime import datetime

def save_complaint(text, sentiment, urgency, category):
    new_data = {
        "Complaint": [text],
        "Category": [category],
        "Sentiment": [sentiment],
        "Urgency": [urgency],
        "Time": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")]
    }

    new_df = pd.DataFrame(new_data)

    try:
        old_df = pd.read_csv("complaints.csv")
        final_df = pd.concat([old_df, new_df], ignore_index=True)
    except:
        final_df = new_df

    final_df.to_csv("complaints.csv", index=False)
