from chatterbox.tts import ChatterboxTTS
import sounddevice as sd
import torch

from modules.tts.base import BaseTTS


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


class ChatterboxEngine(BaseTTS):

    def speak(self, text, voice):

        print(
            f"[VOICE] pitch={voice.pitch} "
            f"speed={voice.speed}"
        )

        wav = model.generate(
            text=text,
            audio_prompt_path="voices/rocky.wav",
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