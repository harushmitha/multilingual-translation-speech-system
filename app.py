from flask import Flask, request, jsonify, send_file, render_template
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from gtts import gTTS
import torch, os

app = Flask(__name__)

model_name = "facebook/nllb-200-distilled-600M"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
device = "cuda" if torch.cuda.is_available() else "cpu"
model = model.to(device)

LANGUAGE_CODES = {
    "English": "eng_Latn",
    "Hindi": "hin_Deva",
    "Telugu": "tel_Telu",
    "Tamil": "tam_Taml",
    "Kannada": "kan_Knda",
    "Malayalam": "mal_Mlym",
    "Marathi": "mar_Deva",
    "Bengali": "ben_Beng",
    "Gujarati": "guj_Gujr",
    "Odia": "ory_Orya",
    "Punjabi": "pan_Guru",
    "Sinhala": "sin_Sinh"
}

GTTS_LANG_MAP = {
    "eng_Latn": "en",
    "hin_Deva": "hi",
    "tel_Telu": "te",
    "tam_Taml": "ta",
    "kan_Knda": "kn",
    "mal_Mlym": "ml",
    "mar_Deva": "mr",
    "ben_Beng": "bn",
    "guj_Gujr": "gu",
    "pan_Guru": "pa",
    "sin_Sinh": "si",
    "ory_Orya": "hi"
}


def translate_text(text, src_lang, tgt_lang):
    tokenizer.src_lang = src_lang
    encoded = tokenizer(text, return_tensors="pt", padding=True).to(device)
    generated = model.generate(**encoded, forced_bos_token_id=tokenizer.convert_tokens_to_ids(tgt_lang))
    translated = tokenizer.decode(generated[0], skip_special_tokens=True)
    return translated


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    text = data.get("text", "")
    src = LANGUAGE_CODES.get(data.get("src_lang"))
    tgt = LANGUAGE_CODES.get(data.get("tgt_lang"))
    tts_enabled = data.get("tts", False)

    translated_text = translate_text(text, src, tgt)

    response = {"translated_text": translated_text}

    if tts_enabled:
        tts_lang = GTTS_LANG_MAP.get(tgt, "en")
        tts = gTTS(text=translated_text, lang=tts_lang, slow=False)
        audio_path = "tts_output.mp3"
        tts.save(audio_path)
        response["audio_url"] = "/audio"

    return jsonify(response)


@app.route("/audio")
def get_audio():
    return send_file("tts_output.mp3", mimetype="audio/mpeg")


if __name__ == "__main__":
    app.run(debug=True)
