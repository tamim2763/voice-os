# 🎙️ VoiceOS — AI Voice-Controlled Desktop Agent

> An intelligent voice-controlled desktop agent that performs PC operations using natural language commands, built with HCI principles at its core.

## Features (Planned)
- 🗣️ Voice-controlled PC operations (offline speech recognition)
- 🤖 AI-powered intent parsing (multi-provider: Groq / Gemini / Azure)
- 🌐 Web search, YouTube playback, WhatsApp messaging
- 📄 PDF reading with text-to-speech
- 🎨 Modern GUI with real-time voice feedback

## Tech Stack
- **Python 3.11+**
- **faster-whisper** — Offline speech-to-text
- **Groq / Gemini / Azure OpenAI** — AI intent parsing
- **Selenium** — Web automation
- **CustomTkinter** — Desktop GUI
- **pyttsx3** — Offline text-to-speech

## Quick Start
```bash
# Clone & setup
git clone https://github.com/YOUR_TEAM/voiceos.git
cd voiceos
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add your API keys

# Run
python src/main.py
```

## Team
Built for the **Human-Computer Interaction** course.

## License
MIT
