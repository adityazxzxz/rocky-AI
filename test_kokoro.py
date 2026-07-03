import json

from kokoro import KPipeline
from phonetic_id import normalize

import sounddevice as sd

from pedalboard import (
    Pedalboard,
    PitchShift,
    Gain,
)

from pedalboard.io import AudioFile

import soundfile as sf

profile = json.load(open("voices/rocky_profile.json"))

pipeline = KPipeline(lang_code="a")

generator = pipeline(

    "Halo saya Rocky. Senang bertemu dengan Anda.",

    voice="af_heart"

)

for _,_,audio in generator:

    sf.write(
        "temp.wav",
        audio,
        24000
    )

board = Pedalboard([

    PitchShift(

        semitones=(
            profile["pitch"]["mean"]-180
        )/40

    ),

    Gain(

        gain_db=1

    )

])

with AudioFile("temp.wav") as f:

    audio = f.read(f.frames)

    sr = f.samplerate

processed = board(audio,sr)

sf.write(

    "rocky.wav",

    processed.T,

    sr

)

sd.play(processed.T,sr)

sd.wait()