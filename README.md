# 🌐 Real-Time Language Translator

A Python-based real-time speech translation application. Speak in one language, and the app instantly translates your voice and reads the translation aloud — using Google Translate, Google Speech Recognition, and gTTS.

---

## ✨ Features

- 🎙️ **Real-time speech recognition** via microphone input
- 🌍 **Multi-language translation** using Google Translate API
- 🔊 **Text-to-speech output** using gTTS (Google Text-to-Speech)
- 🖥️ **Streamlit UI** — intuitive, browser-based interface
- ➕ Supports **100+ languages** with dropdown selection

---

## 🗂️ Project Structure

```
real-time-language-translator/
│
├── docs/
│   └── requirements.txt        # All Python dependencies
│
├── source/
│   └── main.py                 # Main application entry point
│
└── README.md                   # Project documentation
```

---

## 🧱 Tech Stack / Dependencies

| Library | Purpose |
|---|---|
| `streamlit` | Web-based UI framework |
| `SpeechRecognition` | Captures and recognizes speech from microphone |
| `googletrans` | Translates text using Google Translate API |
| `gTTS` | Converts translated text to speech (MP3) |
| `pygame` | Plays the generated MP3 audio |
| `pyaudio` | Microphone access backend for SpeechRecognition |
| `os`, `time` | File management and playback timing |

---

## ⚙️ Setup Instructions

### Prerequisites

- Python 3.8 or higher
- A working microphone
- Internet connection (Google APIs require it)

> **Windows users:** Install [PyAudio](https://pypi.org/project/PyAudio/) via the `.whl` file if `pip install pyaudio` fails:
> ```
> pip install pipwin
> pipwin install pyaudio
> ```

---

### Step 1 — Clone the Repository

```bash
git clone https://github.com/gunarakulangunaretnam/real-time-language-translator.git
cd real-time-language-translator
```

### Step 2 — Install Dependencies

```bash
cd docs
pip install -r requirements.txt
```

### Step 3 — Run the Application

```bash
cd ../source
streamlit run main.py
```

The app will open automatically in your default browser at `http://localhost:8501`.

---

## 🖥️ How to Use

1. **Select Source Language** — the language you will speak in.
2. **Select Target Language** — the language you want to hear the translation in.
3. Click **▶️ Start Translation** — the app begins listening via your microphone.
4. **Speak clearly** into your microphone.
5. The app will:
   - Display what it heard
   - Show the translated text
   - Read the translation aloud
6. Click **⏹️ Stop Translation** to end the session.

---

## 🔧 Code Overview

### `get_language_code(language_name)`
Converts a human-readable language name (e.g., `"French"`) to its BCP-47 language code (`"fr"`).

### `translator_function(spoken_text, from_language, to_language)`
Sends text to the Google Translate API and returns the translated string.

### `text_to_voice(text_data, to_language)`
Uses gTTS to synthesize speech from text, saves it as a temporary MP3, plays it via `pygame.mixer`, then deletes the file.

### `main_process(output_placeholder, from_language, to_language)`
The core loop:
1. Opens the microphone and listens for speech.
2. Sends audio to Google Speech Recognition.
3. Translates the recognized text.
4. Speaks the translation.
5. Repeats until the user clicks **Stop**.

---

## 🌍 Supported Languages (Sample)

| Language | Code | Language | Code |
|---|---|---|---|
| English | en | French | fr |
| Spanish | es | German | de |
| Hindi | hi | Japanese | ja |
| Arabic | ar | Chinese (Simplified) | zh-cn |
| Portuguese | pt | Russian | ru |
| Korean | ko | Italian | it |
| Turkish | tr | Dutch | nl |
| Bengali | bn | Tamil | ta |

> Full list of **100+ supported languages** is available in `source/main.py` inside the `language_mapping` dictionary.

---

## 🐛 Troubleshooting

| Issue | Fix |
|---|---|
| `PyAudio` install fails | Use `pipwin install pyaudio` on Windows |
| `Could not understand audio` | Speak clearly; reduce background noise |
| `Speech Recognition service error` | Check your internet connection |
| `googletrans` errors | Reinstall: `pip install googletrans==4.0.0rc1` |
| App freezes after stopping | Refresh the Streamlit browser tab |

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 🙌 Acknowledgements

- [Google Translate](https://translate.google.com/)
- [Google Speech Recognition](https://cloud.google.com/speech-to-text)
- [gTTS (Google Text-to-Speech)](https://gtts.readthedocs.io/)
- [Streamlit](https://streamlit.io/)
- Original project by [@gunarakulangunaretnam](https://github.com/gunarakulangunaretnam)