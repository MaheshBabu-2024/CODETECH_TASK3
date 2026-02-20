# ==========================================
# CODTECH - SPEECH RECOGNITION SYSTEM
# ==========================================

import speech_recognition as sr
import os

def transcribe_audio(file_path):
    """Transcribes speech from an audio file to text."""
    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile(file_path) as source:
            print("Listening to audio file...")
            audio_data = recognizer.record(source)

        print("Transcribing...")
        text = recognizer.recognize_google(audio_data)
        return text

    except sr.UnknownValueError:
        return "Could not understand the audio."

    except sr.RequestError:
        return "API unavailable. Check internet connection."

    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    audio_path = "audio/sample.wav"

    if not os.path.exists(audio_path):
        print("Audio file not found. Please place sample.wav inside the audio folder.")
    else:
        result = transcribe_audio(audio_path)

        print("\n" + "=" * 50)
        print("TRANSCRIBED TEXT:")
        print("=" * 50)
        print(result)
