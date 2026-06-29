import torch
from ..models.QuestionAnsweringModel import model, tokenizer


def QuestionAnsweringService(question: str, context: str = ""):
    inputs = tokenizer(question, context, return_tensors="pt")

    outputs = model(**inputs)

    start = torch.argmax(outputs.start_logits)
    end = torch.argmax(outputs.end_logits) + 1

    answer = tokenizer.decode(
        inputs["input_ids"][0][start:end], skip_special_tokens=True
    )

    return {"answer":answer}
