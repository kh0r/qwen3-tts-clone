import threading
import numpy as np
import torch
import soundfile as sf
import sounddevice as sd
from transformers import pipeline
from qwen_tts import Qwen3TTSModel

SAMPLE_RATE = 16000
ref_audio = "./audio.wav"


def record_audio(filename: str, sample_rate: int = SAMPLE_RATE) -> None:
    """Record audio from microphone. Press Enter to start, Enter again to stop."""
    audio_chunks = []
    recording = False
    stop_event = threading.Event()

    def audio_callback(indata, frames, time, status):
        if recording:
            audio_chunks.append(indata.copy())

    input("Press Enter to start recording...")
    print("Recording... Press Enter to stop.")
    recording = True

    stream = sd.InputStream(
        samplerate=sample_rate,
        channels=1,
        dtype=np.float32,
        callback=audio_callback,
    )
    stream.start()

    input()  # Wait for Enter to stop
    recording = False
    stream.stop()
    stream.close()

    if audio_chunks:
        audio_data = np.concatenate(audio_chunks, axis=0)
        sf.write(filename, audio_data, sample_rate)
        print(f"Saved recording to {filename}")
    else:
        print("No audio recorded!")


# Record or use existing reference audio
use_mic = input("Record from microphone? [y/N]: ").strip().lower() == "y"
if use_mic:
    record_audio(ref_audio)

# Transcribe reference audio using Whisper
print("Transcribing reference audio with Whisper...")
whisper = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-large-v3",
    torch_dtype=torch.float32,
    device="mps",
)
result = whisper(ref_audio)
ref_text = result["text"]
print(f"Transcribed: {ref_text}")

# Load the TTS model
print("Loading Qwen3-TTS model...")
model = Qwen3TTSModel.from_pretrained(
    "Qwen/Qwen3-TTS-12Hz-0.6B-Base",
    device_map="mps",
    dtype=torch.float32,
)

# Generate speech
wavs, sr = model.generate_voice_clone(
    text="Franz fährt im komplett verwahrlosten Taxi quer durch Bayern.",
    language="German",
    ref_audio=ref_audio,
    ref_text=ref_text,
)

# Save the resulting audio
sf.write("output_voice_clone.wav", wavs[0], sr)
print("Audio saved to output_voice_clone.wav")
