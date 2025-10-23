"""
Speech recognition and text-to-speech functionality
"""

import threading
import speech_recognition as sr
import pyttsx3
from .config import SPEECH_TIMEOUT, PHRASE_TIME_LIMIT


class SpeechHandler:
    """Handles speech recognition and text-to-speech operations"""
    
    def __init__(self):
        """Initialize speech recognition and TTS engine"""
        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.mic = None
        
        # Initialize microphone
        try:
            self.mic = sr.Microphone()
        except Exception as e:
            print("Warning: microphone not available or PyAudio missing:", e)
            print("You can still type queries (see instructions).")
    
    def speak(self, text: str):
        """Synchronous speak; can be replaced with gTTS for higher quality."""
        self.engine.say(text)
        self.engine.runAndWait()
    
    def speak_async(self, text: str):
        """Speak text in background thread to avoid blocking"""
        t = threading.Thread(target=self.speak, args=(text,), daemon=True)
        t.start()
    
    def listen(self, timeout=SPEECH_TIMEOUT, phrase_time_limit=PHRASE_TIME_LIMIT):
        """Listen using microphone and return transcript (fallback to text input)."""
        if self.mic is None:
            return input("Type your query (mic not available): ")
        
        with self.mic as source:
            print("🎙️  Listening... (speak now)")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.4)
            try:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            except sr.WaitTimeoutError:
                print("No speech detected. Try typing.")
                return input("Type your query: ")

        try:
            text = self.recognizer.recognize_google(audio)
            print("You said:", text)
            return text
        except sr.UnknownValueError:
            print("Could not understand audio.")
            return input("Type your query: ")
        except sr.RequestError as e:
            print("Speech recognition service error:", e)
            return input("Type your query: ")
