import streamlit as st
import speech_recognition as sr
from streamlit_webrtc import webrtc_streamer, AudioProcessorBase
import av

st.set_page_config(page_title="Live Speech to Text", layout="centered")

st.title("🎙️ Live Speech to Text")
st.write("Speak through your microphone and get real-time transcription")

recognizer = sr.Recognizer()

class AudioProcessor(AudioProcessorBase):
    def __init__(self):
        self.audio_data = b""

    def recv(self, frame: av.AudioFrame):
        audio = frame.to_ndarray().tobytes()
        self.audio_data += audio
        return frame

ctx = webrtc_streamer(
    key="speech-to-text",
    audio_processor_factory=AudioProcessor,
    media_stream_constraints={"audio": True, "video": False},
)

if ctx.audio_processor:
    if st.button("📝 Convert Speech to Text"):
        try:
            audio_data = ctx.audio_processor.audio_data

            audio = sr.AudioData(
                audio_data,
                sample_rate=48000,
                sample_width=2
            )

            text = recognizer.recognize_google(audio)
            st.success("Recognized Text:")
            st.write(text)

        except sr.UnknownValueError:
            st.error("Could not understand audio")
        except sr.RequestError as e:
            st.error(f"API Error: {e}")
