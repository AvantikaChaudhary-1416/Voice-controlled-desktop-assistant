import subprocess

VOICE_MODEL = "voices/en_US-lessac-medium.onnx"
VOICE_CONFIG = "voices/en_US-lessac-medium.onnx.json"

import sounddevice as sd
import soundfile as sf

OUTPUT_FILE = "temp.wav"


def speak(text):
    # Generate speech using Piper
    subprocess.run(
        [
            "piper",
            "-m", VOICE_MODEL,
            "-c", VOICE_CONFIG,
            "-f", OUTPUT_FILE,
        ],
        input=text,
        text=True,
        check=True,
    )

    data, samplerate = sf.read(OUTPUT_FILE)
    sd.play(data, samplerate)
    sd.wait()