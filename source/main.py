import os
import time
import tempfile
import streamlit as st
import speech_recognition as sr
from gtts import gTTS
from deep_translator import GoogleTranslator
import subprocess
import sys
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav

# Language name to language code mapping
language_mapping = {
    "Afrikaans": "af", "Albanian": "sq", "Amharic": "am", "Arabic": "ar",
    "Armenian": "hy", "Azerbaijani": "az", "Basque": "eu", "Belarusian": "be",
    "Bengali": "bn", "Bosnian": "bs", "Bulgarian": "bg", "Catalan": "ca",
    "Chinese (Simplified)": "zh-CN", "Chinese (Traditional)": "zh-TW",
    "Croatian": "hr", "Czech": "cs", "Danish": "da", "Dutch": "nl",
    "English": "en", "Estonian": "et", "Finnish": "fi", "French": "fr",
    "German": "de", "Greek": "el", "Gujarati": "gu", "Hebrew": "he",
    "Hindi": "hi", "Hungarian": "hu", "Icelandic": "is", "Indonesian": "id",
    "Irish": "ga", "Italian": "it", "Japanese": "ja", "Kannada": "kn",
    "Korean": "ko", "Latvian": "lv", "Lithuanian": "lt", "Malay": "ms",
    "Malayalam": "ml", "Maltese": "mt", "Marathi": "mr", "Nepali": "ne",
    "Norwegian": "no", "Persian": "fa", "Polish": "pl", "Portuguese": "pt",
    "Punjabi": "pa", "Romanian": "ro", "Russian": "ru", "Serbian": "sr",
    "Sinhala": "si", "Slovak": "sk", "Slovenian": "sl", "Somali": "so",
    "Spanish": "es", "Swahili": "sw", "Swedish": "sv", "Tamil": "ta",
    "Telugu": "te", "Thai": "th", "Turkish": "tr", "Ukrainian": "uk",
    "Urdu": "ur", "Vietnamese": "vi", "Welsh": "cy", "Zulu": "zu",
}


def get_language_code(language_name: str) -> str:
    return language_mapping.get(language_name, "en")


def translator_function(spoken_text: str, from_language: str, to_language: str) -> str:
    translated = GoogleTranslator(source=from_language, target=to_language).translate(spoken_text)
    return translated


def text_to_voice(text_data: str, to_language: str) -> None:
    tts = gTTS(text=text_data, lang=to_language, slow=False)
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        audio_file = f.name
    tts.save(audio_file)
    if sys.platform == "win32":
        os.startfile(audio_file)
        time.sleep(3)
    try:
        os.remove(audio_file)
    except:
        pass


def record_audio(duration=5, samplerate=16000):
    """Record audio using sounddevice instead of pyaudio"""
    audio_data = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()
    return audio_data, samplerate


def main_process(output_placeholder, from_language: str, to_language: str) -> None:
    recognizer = sr.Recognizer()

    while st.session_state.get("run", False):
        output_placeholder.text("🎙️ Listening... Please speak now! (5 seconds)")

        try:
            # Record using sounddevice
            audio_data, samplerate = record_audio(duration=5)

            # Save to temp wav file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
                wav_file = f.name
            wav.write(wav_file, samplerate, audio_data)

            output_placeholder.text("🔍 Recognizing speech...")

            # Use speech_recognition on the wav file
            with sr.AudioFile(wav_file) as source:
                audio = recognizer.record(source)

            os.remove(wav_file)

            spoken_text = recognizer.recognize_google(audio, language=from_language)
            output_placeholder.text(f"🗣️ You said: {spoken_text}")

            output_placeholder.text("🌐 Translating...")
            translated_text = translator_function(spoken_text, from_language, to_language)
            output_placeholder.markdown(f"✅ **Translation:** {translated_text}")

            text_to_voice(translated_text, to_language)

        except sr.UnknownValueError:
            output_placeholder.text("❌ Could not understand. Please speak clearly and try again.")
        except sr.RequestError as e:
            output_placeholder.text(f"❌ Speech Recognition error: {e}")
        except Exception as e:
            output_placeholder.text(f"❌ Error: {e}")


def main():
    st.set_page_config(page_title="Real-Time Language Translator", page_icon="🌐")
    st.title("🌐 Real-Time Language Translator")
    st.markdown("Speak in one language and hear the translation instantly!")

    if "run" not in st.session_state:
        st.session_state["run"] = False

    language_list = sorted(language_mapping.keys())

    col1, col2 = st.columns(2)
    with col1:
        from_language_name = st.selectbox("🔊 Source Language", language_list,
                                           index=language_list.index("English"))
    with col2:
        to_language_name = st.selectbox("🔈 Target Language", language_list,
                                         index=language_list.index("Telugu"))

    from_language_code = get_language_code(from_language_name)
    to_language_code = get_language_code(to_language_name)

    col3, col4 = st.columns(2)
    with col3:
        if st.button("▶️ Start Translation", use_container_width=True):
            st.session_state["run"] = True
    with col4:
        if st.button("⏹️ Stop Translation", use_container_width=True):
            st.session_state["run"] = False

    output_placeholder = st.empty()

    if st.session_state["run"]:
        main_process(output_placeholder, from_language_code, to_language_code)
    else:
        output_placeholder.info("Press **▶️ Start Translation** and begin speaking.")


if __name__ == "__main__":
    main()