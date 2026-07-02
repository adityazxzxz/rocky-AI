from faster_whisper import WhisperModel

from config import WHISPER_MODEL

model = WhisperModel(
    WHISPER_MODEL,
    device="cpu",
    compute_type="int8",
)


def transcribe(audio_file):

    segments, _ = model.transcribe(
        str(audio_file),
        language="id",
    )

    text = ""

    for seg in segments:
        text += seg.text

    return text.strip()