from transformers import pipeline

sentiment = pipeline("sentiment-analysis")

texts = [
    "I love working on AI projects!",
    "The market outlook looks very uncertain.",
    "This product is terrible and a waste of money."
]

for t in texts:
    result = sentiment(t)[0]
    print(f"Text: {t}\nLabel: {result['label']}, Score: {result['score']:.2f}\n")
