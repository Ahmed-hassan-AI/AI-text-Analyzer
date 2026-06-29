from transformers import AutoTokenizer, AutoModelForQuestionAnswering

model_name = "deepset/xlm-roberta-large-squad2"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForQuestionAnswering.from_pretrained(model_name)

print("loaded")
