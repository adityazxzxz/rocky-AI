import argparse
import json
import subprocess

import soundfile as sf
from kokoro import KPipeline

# =====================================
# Default Text
# =====================================

DEFAULT_TEXT = """
Halo.

Saya Rocky.

Senang bertemu dengan Anda.
"""

# =====================================
# CLI
# =====================================

parser = argparse.ArgumentParser(
    description="Rocky Voice Playground"
)

parser.add_argument(
    "--voice",
    default=None,
    help="Override voice"
)

parser.add_argument(
    "--text",
    default=DEFAULT_TEXT,
    help="Text"
)

args = parser.parse_args()

# =====================================
# Load Profile
# =====================================

with open("profile.json", "r") as f:
    profile = json.load(f)

voice = args.voice or profile["voice"]
speed = profile["speed"]

effects = profile["effects"]

# =====================================
# Kokoro
# =====================================

pipeline = KPipeline(lang_code="a")

generator = pipeline(
    args.text,
    voice=voice,
    speed=speed
)

# =====================================
# Save Raw Audio
# =====================================

print("Generating voice...")

for _, _, audio in generator:

    if hasattr(audio, "detach"):
        audio = audio.detach().cpu().numpy()

    sf.write(
        "generated_raw.wav",
        audio,
        24000
    )

print("Raw audio saved.")

# =====================================
# Build FFmpeg Filter
# =====================================

filters = []

if effects.get("normalize", False):
    filters.append("dynaudnorm")

if effects.get("compressor", False):
    filters.append("acompressor")

if effects.get("loudnorm", False):
    filters.append("loudnorm")

bass = effects.get("bass", 0)
if bass != 0:
    filters.append(f"bass=g={bass}")

treble = effects.get("treble", 0)
if treble != 0:
    filters.append(f"treble=g={treble}")

highpass = effects.get("highpass", 0)
if highpass > 0:
    filters.append(f"highpass=f={highpass}")

lowpass = effects.get("lowpass", 0)
if lowpass > 0:
    filters.append(f"lowpass=f={lowpass}")

reverb = effects.get("reverb", 0)

if reverb > 0:
    filters.append(
        f"aecho=0.8:0.9:60:{reverb}"
    )

filter_chain = ",".join(filters)

# =====================================
# FFmpeg
# =====================================

print("Processing with FFmpeg...")

cmd = [
    "ffmpeg",
    "-y",
    "-loglevel",
    "error",
    "-i",
    "generated_raw.wav",
]

if filter_chain:
    cmd += [
        "-af",
        filter_chain
    ]

cmd.append("generated.wav")

subprocess.run(cmd, check=True)

# =====================================
# Done
# =====================================

print()

print("===================================")
print("Rocky Voice Playground")
print("===================================")

print(f"Voice      : {voice}")
print(f"Speed      : {speed}")

print()

print("Effects")

for k, v in effects.items():
    print(f"  {k:12}: {v}")

print()

print("Generated")

print("  generated_raw.wav")

print("  generated.wav")