import sounddevice as sd
from scipy.io.wavfile import write

from config import (
    SAMPLE_RATE,
    RECORD_SECONDS,
    INPUT_AUDIO,
)


def record():

    audio = sd.rec(
        int(RECORD_SECONDS * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16",
    )

    sd.wait()

    write(
        INPUT_AUDIO,
        SAMPLE_RATE,
        audio,
    )

    return INPUT_AUDIO