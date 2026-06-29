from .service.SentimentAnalysisService import SentimentAnalysisService
from .service.SummarizationSentence import summarizationService
from .service.QuestionAnsweringService import QuestionAnsweringService
from .service.MachineTranslationService import translationService
from .service.NamedEntityRecognitionService import NamedEntityRecognitionService
from .entity import (
    SentimentAnalysisBody,
    SummarizationBody,
    MachineTranslationBody,
    QuestionAnsweringBody,
    NamedEntityRecognitionBody,
)
from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.post("/sentiment-analysis")
def sentimentAnalysisController(body: SentimentAnalysisBody):
    sentences = body.sentences
    return SentimentAnalysisService(sentences)


@app.post("/summarization")
def summarizationController(body: SummarizationBody):
    sentence = body.sentence
    return summarizationService(sentence)


@app.post("/question-answering")
def QuestionAnsweringController(body: QuestionAnsweringBody):

    return QuestionAnsweringService(question=body.question, context=body.context)


@app.post("/machine-translation")
def MachineTranslationController(body: MachineTranslationBody):
    text = body.text
    source_language = body.source_language
    target_language = body.target_language
    return translationService(text, body.target_language, source_language)


@app.post("/named-entity-recognition")
def NamedEntityRecognitionController(body: NamedEntityRecognitionBody):

    return NamedEntityRecognitionService(body.sentence)
