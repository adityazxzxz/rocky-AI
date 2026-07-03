import json
import librosa
import numpy as np

REFERENCE = "reference.wav"

print("Analyzing reference.wav ...")

y, sr = librosa.load(REFERENCE, sr=None)

duration = librosa.get_duration(y=y, sr=sr)

# ======================
# Pitch
# ======================

f0, _, _ = librosa.pyin(
    y,
    sr=sr,
    fmin=70,
    fmax=300
)

pitch = f0[~np.isnan(f0)]

pitch_mean = float(np.mean(pitch))
pitch_std = float(np.std(pitch))

# ======================
# Energy
# ======================

rms = librosa.feature.rms(y=y)[0]
energy = float(np.mean(rms))

# ======================
# Brightness
# ======================

centroid = librosa.feature.spectral_centroid(
    y=y,
    sr=sr
)[0]

brightness = float(np.mean(centroid))

# ======================
# Speech Rate
# ======================

onsets = librosa.onset.onset_detect(
    y=y,
    sr=sr
)

speech_rate = len(onsets) / duration

profile = {
    "pitch": round(pitch_mean, 2),
    "pitch_std": round(pitch_std, 2),
    "speech_rate": round(speech_rate, 2),
    "brightness": round(brightness, 2),
    "energy": round(energy, 4),

    # Editable nanti
    "voice": "am_adam",
    "speed": 1.0,
    "pitch_shift": 0,
    "formant_shift": 0,
    "gain_db": 0
}

with open("profile.json", "w") as f:
    json.dump(profile, f, indent=4)

print()
print("Analysis Complete")
print("=================")
print(json.dumps(profile, indent=4))
print()
print("Saved -> profile.json")