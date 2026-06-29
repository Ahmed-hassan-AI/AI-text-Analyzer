import re
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

WHITESPACE_HANDLER = lambda x: re.sub(r"\s+", " ", x.strip())

model_name = "csebuetnlp/mT5_multilingual_XLSum"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


def summarizationModel(sentence: str):

    input_ids = tokenizer(
        WHITESPACE_HANDLER(sentence),
        return_tensors="pt",
        truncation=True,
        max_length=512,
    )["input_ids"]

    output_ids = model.generate(
        input_ids=input_ids,
        max_length=84,
        num_beams=4,
        no_repeat_ngram_size=2,
    )

    summary = tokenizer.decode(
        output_ids[0],
        skip_special_tokens=True,
        clean_up_tokenization_spaces=False,
    )

    return {"summary": summary}