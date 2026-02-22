from transformers import pipeline
import warnings

warnings.filterwarnings("ignore")

print("Loading summarization model...")

summarizer_model = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)

print("Model loaded successfully.")