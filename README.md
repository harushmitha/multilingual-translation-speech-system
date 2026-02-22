# Multilingual Translation & Speech System

A Flask-based web application that provides real-time text translation between multiple languages with optional text-to-speech functionality. Built using Facebook's NLLB-200 model for high-quality multilingual translation.

## Features

- **Multi-language Translation**: Supports 12 languages including English, Hindi, Telugu, Tamil, Kannada, Malayalam, Marathi, Bengali, Gujarati, Odia, Punjabi, and Sinhala
- **Text-to-Speech**: Convert translated text to audio using Google Text-to-Speech (gTTS)
- **Web Interface**: Clean, user-friendly web interface for easy interaction
- **GPU Support**: Automatically utilizes CUDA if available for faster processing
- **RESTful API**: JSON-based API for programmatic access

## Supported Languages

| Language | Code | TTS Support |
|----------|------|-------------|
| English | eng_Latn | ✅ |
| Hindi | hin_Deva | ✅ |
| Telugu | tel_Telu | ✅ |
| Tamil | tam_Taml | ✅ |
| Kannada | kan_Knda | ✅ |
| Malayalam | mal_Mlym | ✅ |
| Marathi | mar_Deva | ✅ |
| Bengali | ben_Beng | ✅ |
| Gujarati | guj_Gujr | ✅ |
| Odia | ory_Orya | ✅ |
| Punjabi | pan_Guru | ✅ |
| Sinhala | sin_Sinh | ✅ |

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd multilingual-translation-speech-system
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   Open your browser and navigate to `http://localhost:5000`

## Requirements

- Python 3.7+
- Flask 3.0.3
- transformers 4.44.2
- torch 2.0.0+
- gTTS 2.5.1
- sentencepiece

## API Usage

### Translation Endpoint

**POST** `/translate`

**Request Body:**
```json
{
    "text": "Hello, how are you?",
    "src_lang": "English",
    "tgt_lang": "Hindi",
    "tts": true
}
```

**Response:**
```json
{
    "translated_text": "नमस्ते, आप कैसे हैं?",
    "audio_url": "/audio"
}
```

### Audio Endpoint

**GET** `/audio`

Returns the generated audio file for the last translation with TTS enabled.

## Model Information

This application uses Facebook's **NLLB-200-distilled-600M** model, which provides:
- High-quality translation across 200+ languages
- Efficient processing with the distilled version
- Support for low-resource languages
- State-of-the-art multilingual capabilities

## Hardware Requirements

- **Minimum**: 4GB RAM, CPU-only processing
- **Recommended**: 8GB+ RAM, NVIDIA GPU with CUDA support for faster translation
- **Storage**: ~2GB for model files (downloaded automatically on first run)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source. Please check the license file for more details.

## Troubleshooting

**Common Issues:**

1. **Model download fails**: Ensure stable internet connection for initial model download
2. **CUDA out of memory**: Reduce batch size or use CPU-only mode
3. **Audio not playing**: Check browser audio permissions and file format support

**Performance Tips:**

- Use GPU acceleration when available
- Keep translation text under 512 tokens for optimal performance
- Cache frequently used translations for better response times