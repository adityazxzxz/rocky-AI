import queue

import numpy as np
import sounddevice as sd
import soundfile as sf
import webrtcvad

from config import (
    INPUT_AUDIO,
    SAMPLE_RATE,
    FRAME_DURATION_MS,
    VAD_MODE,
    VAD_SILENCE_FRAMES,
)

vad = webrtcvad.Vad(VAD_MODE)

FRAME_SIZE = int(
    SAMPLE_RATE * FRAME_DURATION_MS / 1000
)

q = queue.Queue()


def callback(indata, frames, time, status):

    q.put(bytes(indata))


def listen():

    print("🎤 Listening...")

    voiced = []

    started = False

    silence = 0

    silence_limit = VAD_SILENCE_FRAMES

    with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=FRAME_SIZE,
        channels=1,
        dtype="int16",
        callback=callback,
    ):

        while True:

            frame = q.get()

            speech = vad.is_speech(
                frame,
                SAMPLE_RATE,
            )

            if speech:

                started = True

                silence = 0

                voiced.append(frame)

            elif started:

                silence += 1

                voiced.append(frame)

                if silence > silence_limit:

                    break

    audio = np.frombuffer(
        b"".join(voiced),
        dtype=np.int16,
    )

    sf.write(
        INPUT_AUDIO,
        audio,
        SAMPLE_RATE,
    )

    return INPUT_AUDIO