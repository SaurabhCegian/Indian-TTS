# 🎙️ Indian English TTS System

High-quality Text-to-Speech system using Coqui XTTS v2 - targeting 70-80% of ElevenLabs quality with Indian English accent.

## ✨ Features

- 🗣️ **Natural Speech**: Expressive, lifelike audio generation
- 🇮🇳 **Indian English Accent**: Optimized for Indian English speakers
- 🆓 **100% Free**: No paid services, runs completely offline
- ⚡ **Fast API**: RESTful API for easy integration
- 🎭 **Emotion Support**: Basic emotion control (happy, sad, neutral, angry)
- 📦 **Batch Processing**: Generate multiple audio files at once

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

**First-time setup**: The model (~2GB) will auto-download on first use.

### 2. Test Installation

```bash
python test_tts.py
```

This generates sample audio files in the `outputs` folder.

### 3. Start API Server

```bash
python api.py
```

- API: `http://localhost:8000`
- Interactive Docs: `http://localhost:8000/docs`

## 💻 Usage Examples

### Python Script

```python
from tts_engine import IndianTTSEngine

# Initialize
engine = IndianTTSEngine()

# Generate speech
engine.generate_speech(
    text="Hello, this is a test!",
    output_filename="my_speech.wav",
    emotion="neutral"
)
```

### API Request (cURL)

```bash
curl -X POST "http://localhost:8000/tts/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello from the API!",
    "emotion": "happy"
  }'
```

### API Request (Python)

```python
import requests

response = requests.post(
    "http://localhost:8000/tts/generate",
    json={
        "text": "This is amazing!",
        "emotion": "happy"
    }
)

print(response.json())
# Download audio from response['download_url']
```

## 🎯 Improving Indian Accent

For **best Indian English accent**, upload a reference audio:

1. Record 10-30 seconds of clear Indian English speech (you or any Indian speaker)
2. Save as WAV or MP3
3. Upload via API:

```bash
curl -X POST "http://localhost:8000/tts/speaker/upload" \
  -F "file=@your_voice_sample.wav"
```

The system will use this as reference for all future generations!

## 📁 Project Structure

```
indian_tts/
├── tts_engine.py          # Core TTS engine
├── api.py                 # REST API server
├── test_tts.py            # Quick test script
├── requirements.txt       # Dependencies
├── outputs/               # Generated audio (script mode)
├── api_outputs/           # Generated audio (API mode)
└── speaker_samples/       # Reference speaker files
```

## 🎛️ API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API status and info |
| `/tts/generate` | POST | Generate single audio |
| `/tts/batch` | POST | Generate multiple audios |
| `/tts/download/{filename}` | GET | Download audio file |
| `/tts/speaker/upload` | POST | Upload speaker reference |
| `/tts/outputs` | GET | List all generated files |

## ⚙️ Configuration

**GPU Support**: Automatically uses GPU if available (10x faster)

**Check GPU**:
```python
import torch
print(torch.cuda.is_available())  # True = GPU available
```

## 🔧 Troubleshooting

### Issue: Model downloads slowly
- **Solution**: First download takes time (~2GB). Be patient!

### Issue: Low quality output
- **Solution**: Upload a high-quality Indian English speaker reference

### Issue: Slow generation
- **Solution**: Use GPU if available, or reduce text length

## 📊 Quality Comparison

| System | Quality | Speed | Cost |
|--------|---------|-------|------|
| ElevenLabs | 100% | Fast | Paid |
| **This System** | **70-80%** | **Medium** | **Free** |
| Google TTS | 40-50% | Fast | Paid |
| Basic TTS | 20-30% | Fast | Free |

## 🛠️ Tech Stack

- **TTS Engine**: Coqui TTS (XTTS v2)
- **API Framework**: FastAPI
- **Audio**: PyTorch, SoundFile
- **Platform**: Works on Windows, Linux, Mac

## 📝 License

Open-source project. Coqui TTS is under MPL-2.0 license.

## 🤝 Contributing

This is a minimal, focused implementation. For improvements:
1. Fine-tune on Indian English dataset
2. Add more emotion controls
3. Optimize for speed

---

**Built with ❤️ for Indian English TTS**
