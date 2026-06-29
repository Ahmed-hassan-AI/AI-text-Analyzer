from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

model_name = "tabularisai/multilingual-emotion-classification"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)
model.eval()


LABELS = [
    "anger",
    "contempt",
    "disgust",
    "fear",
    "frustration",
    "gratitude",
    "joy",
    "love",
    "neutral",
    "sadness",
    "surprise",
]


@torch.no_grad()
def predict_emotions(texts, threshold: float = 0.5):
    inputs = tokenizer(
        texts,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=192,
    )

    probs = torch.sigmoid(model(**inputs).logits).cpu().numpy()

    results = []

    for row in probs:

        picked = [
            (LABELS[i], float(row[i]))
            for i in range(len(LABELS))
            if row[i] >= threshold
        ]

        picked.sort(key=lambda x: x[1], reverse=True)
        results.append(picked or [("neutral", float(row[LABELS.index("neutral")]))])

    return results
