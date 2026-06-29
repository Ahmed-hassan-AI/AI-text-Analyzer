from ..models.NamedEntityRecognitionModel import ner


def NamedEntityRecognitionService(text: str):
    result = ner(text)
    return [
        {
            "text": item["word"],
            "label": item["entity_group"],
            "score": float(item["score"]),
        }
        for item in result
    ]
