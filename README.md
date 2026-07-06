# VoiceOS — AI Voice-Controlled Desktop Agent

> An intelligent voice-controlled desktop agent that performs PC operations using natural language commands, built with HCI principles at its core.

## Features & Capabilities

VoiceOS is capable of parsing natural language voice commands and executing the following actions on your desktop:

### 1. Web Browsing
- **Open Websites**: Open any specific website URL in your browser (e.g., "Open Khan Academy").
- **Google Search**: Perform a Google search for any query (e.g., "Search for a calculus book").
- **Incognito Mode**: All browsing actions support opening in Incognito/Private mode (e.g., "Search Google in incognito for...").

### 2. YouTube Automation
- **Search YouTube**: Open YouTube and show search results for a query (e.g., "Search YouTube for space music").
- **Play Videos**: Search YouTube and *automatically play* a specific video from the search results (e.g., "Play the first video", "Play the second song").

### 3. WhatsApp Automation
- **Send Messages**: Automatically opens WhatsApp Web, searches for a contact, types your message, and sends it using keyboard automation. Fully supports sending messages to yourself.
- **Send Files**: Automatically attaches and sends local files to a contact using Selenium automation.

### 4. Desktop Applications & Files
- **App Launcher**: Launch local desktop applications (e.g., "Open Chrome", "Open calculator", "Open text editor").
- **PDF Reader**: Open local PDF files, with optional text-to-speech reading support.

### 5. Advanced AI Features
- **Multi-Step Execution**: Can parse and execute multiple actions from a single sentence (e.g., "Open Chrome and search for calculus").
- **Conversational Memory**: Remembers context from previous turns (e.g., if you search for "space music", and then in the next prompt say "Play the first one", it remembers what you searched for).

---

## Tech Stack
- **Python 3.11+**
- **faster-whisper** — Offline speech-to-text
- **Groq / Gemini / Azure OpenAI** — AI intent parsing (LLM)
- **PyAutoGUI & Selenium** — GUI and Web automation
- **CustomTkinter** — Desktop GUI
- **pyttsx3** — Offline text-to-speech

---

## Setup Instructions

### Prerequisites
Make sure you have **Python 3.11** or newer installed.

**Linux Users Only:**
You may need system dependencies for PyAutoGUI and audio processing. If you encounter installation errors, run:
```bash
sudo apt-get install python3-tk python3-dev scrot portaudio19-dev
```

### 1. Clone the repository
```bash
git clone https://github.com/tamim2763/VoiceOS.git
cd VoiceOS
```

### 2. Set up Virtual Environment & Install Dependencies

**For Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**For Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Environment Variables (API Keys)
VoiceOS uses AI models to parse your voice commands into actions. You will need to provide API keys for the providers you wish to use.

1. Create a copy of the example environment file:
   - **Linux / macOS:** `cp .env.example .env`
   - **Windows:** `copy .env.example .env`
2. Open the `.env` file in a text editor and insert your API keys (e.g., `GROQ_API_KEY`, `GEMINI_API_KEY`). At least one provider is required for intent parsing.

### 4. Run the Application

**For Linux / macOS:**
```bash
# Ensure the virtual environment is active first!
source venv/bin/activate
python src/main.py
```

**For Windows:**
```cmd
# Ensure the virtual environment is active first!
venv\Scripts\activate
python src\main.py
```
