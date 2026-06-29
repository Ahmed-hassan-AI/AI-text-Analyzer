from ..models.SentimentAnalysisModel import predict_emotions


def SentimentAnalysisService(texts: list[str]):
    predicts = predict_emotions(texts)
    results = []

    for index, prediction in enumerate(predicts):
        label, score = prediction[0]
        results.append({"label": label, "predict": score, "text": texts[index]})
    return results
