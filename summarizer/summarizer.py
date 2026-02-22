from models.model_loader import summarizer_model

def summarize_text(text):
    summary = summarizer_model(
        text,
        max_length=150,
        min_length=50,
        do_sample=False
    )
    return summary[0]["summary_text"]