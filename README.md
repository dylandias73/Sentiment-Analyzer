# Sentiment-Analyzer
 (Customer Review Analysis)
 # 📌 Overview

This project is a simple AI Sentiment Analyzer that classifies text as Positive or Negative using Hugging Face’s pre-trained models.
It can be applied to: Customer review analysis
                      Social media monitoring
                      Market research insights

# 🚀 How It Works

Loads Hugging Face’s sentiment-analysis pipeline.
Accepts text input (reviews, comments, feedback).
Outputs a sentiment label and confidence score.

# 📂 Example Code
from transformers import pipeline

sentiment = pipeline("sentiment-analysis")
print(sentiment("I love working on AI projects!"))

# 📊 Example Output
Text: I love working on AI projects!
Label: POSITIVE, Score: 0.999

# 💡 Future Improvements

Add batch sentiment analysis for multiple reviews.

Build a Streamlit/Gradio app for real-time feedback analysis.

# 🧑‍💻 Author

Dylan Dias – GitHub
