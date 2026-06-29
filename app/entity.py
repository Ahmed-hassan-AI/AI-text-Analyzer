from typing import Literal
from pydantic import BaseModel, Field


class SentimentAnalysisBody(BaseModel):
    sentences: list[str]


class NamedEntityRecognitionBody(BaseModel):
    sentence: str = Field(..., min_length=1)


class SummarizationBody(BaseModel):
    sentence: str


class QuestionAnsweringBody(BaseModel):
    question: str = Field(..., min_length=1)
    context: str


class MachineTranslationBody(BaseModel):
    text: str = Field(..., min_length=1)
    source_language: Literal[
        "ar",
        "en",
        "fr",
        "de",
        "es",
        "it",
        "pt",
        "ru",
        "zh",
        "ja",
        "ko",
        "tr",
        "hi",
        "ur",
        "fa",
        "nl",
        "pl",
        "uk",
        "sv",
        "da",
    ]
    target_language: Literal[
        "ar",
        "en",
        "fr",
        "de",
        "es",
        "it",
        "pt",
        "ru",
        "zh",
        "ja",
        "ko",
        "tr",
        "hi",
        "ur",
        "fa",
        "nl",
        "pl",
        "uk",
        "sv",
        "da",
    ]
