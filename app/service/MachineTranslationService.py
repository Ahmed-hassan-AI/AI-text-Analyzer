from ..models.MachineTranslationModel import tokenizer, model

LANGUAGES = {
    "ar": "arb_Arab",
    "en": "eng_Latn",
    "fr": "fra_Latn",
    "de": "deu_Latn",
    "es": "spa_Latn",
    "it": "ita_Latn",
    "pt": "por_Latn",
    "ru": "rus_Cyrl",
    "zh": "zho_Hans",
    "ja": "jpn_Jpan",
    "ko": "kor_Hang",
    "tr": "tur_Latn",
    "hi": "hin_Deva",
    "ur": "urd_Arab",
    "fa": "pes_Arab",
    "nl": "nld_Latn",
    "pl": "pol_Latn",
    "uk": "ukr_Cyrl",
    "sv": "swe_Latn",
    "da": "dan_Latn",
}

def translationService(text: str,target_lang:str, source_lang:str):
    source_lang = LANGUAGES[source_lang]
    tarpost_lang = LANGUAGES[target_lang]
    tokenizer.src_lang = source_lang
    inputs = tokenizer(text, return_tensors="pt")
    translated_tokens = model.generate(
        **inputs, forced_bos_token_id=tokenizer.convert_tokens_to_ids(tarpost_lang)
    )
    translation = tokenizer.batch_decode(translated_tokens, skip_special_tokens=True)
    return {"translation":translation[0]}
