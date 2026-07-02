from chatterbox.tts import ChatterboxTTS
import torch
import sounddevice as sd

from config import (
    VOICE_SAMPLE,
)

if torch.backends.mps.is_available():
    DEVICE = "mps"
elif torch.cuda.is_available():
    DEVICE = "cuda"
else:
    DEVICE = "cpu"

print(f"Loading Chatterbox ({DEVICE})...")

model = ChatterboxTTS.from_pretrained(
    device=DEVICE
)

print("Chatterbox Ready")


class TTS:

    def __init__(self, voice):

        self.voice = voice

    def speak(self, text):

        if not text:
            return

        print()

        print("=" * 60)

        print("VOICE ENGINE")

        print("=" * 60)

        print(f"Pitch Shift : {self.voice.pitch}")
        print(f"Speed       : {self.voice.speed}")
        print(f"Gain        : {self.voice.gain}")

        print("=" * 60)

        wav = model.generate(
            text=text,
            audio_prompt_path=str(
                VOICE_SAMPLE
            ),
        )

        wav = (
            wav.squeeze()
            .detach()
            .cpu()
            .numpy()
            .astype("float32")
        )

        sd.play(
            wav,
            samplerate=24000,
        )

        sd.wait()