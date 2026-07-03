import json
import librosa
import numpy as np

VOICE_FILE = "voices/rocky.wav"

y, sr = librosa.load(VOICE_FILE, sr=None)

duration = librosa.get_duration(y=y, sr=sr)

# -------------------------
# Pitch
# -------------------------

f0, voiced_flag, voiced_probs = librosa.pyin(
    y,
    sr=sr,
    fmin=70,
    fmax=300
)

pitch = f0[~np.isnan(f0)]

pitch_mean = float(np.mean(pitch))
pitch_std = float(np.std(pitch))
pitch_min = float(np.min(pitch))
pitch_max = float(np.max(pitch))

# -------------------------
# RMS
# -------------------------

rms = librosa.feature.rms(y=y)[0]

# -------------------------
# Spectral
# -------------------------

centroid = librosa.feature.spectral_centroid(y=y, sr=sr)[0]

bandwidth = librosa.feature.spectral_bandwidth(y=y, sr=sr)[0]

rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)[0]

zcr = librosa.feature.zero_crossing_rate(y)[0]

# -------------------------
# MFCC
# -------------------------

mfcc = librosa.feature.mfcc(
    y=y,
    sr=sr,
    n_mfcc=20
)

mfcc_mean = np.mean(mfcc, axis=1).tolist()

# -------------------------
# Chroma
# -------------------------

chroma = librosa.feature.chroma_stft(
    y=y,
    sr=sr
)

chroma_mean = np.mean(chroma, axis=1).tolist()

# -------------------------
# Estimated speaking rate
# -------------------------

onsets = librosa.onset.onset_detect(
    y=y,
    sr=sr
)

speaking_rate = len(onsets) / duration

profile = {

    "sample_rate": sr,

    "duration": duration,

    "pitch": {

        "mean": pitch_mean,

        "std": pitch_std,

        "min": pitch_min,

        "max": pitch_max

    },

    "energy": {

        "rms": float(np.mean(rms)),

        "dynamic": float(np.max(rms)-np.min(rms))

    },

    "spectral": {

        "centroid": float(np.mean(centroid)),

        "bandwidth": float(np.mean(bandwidth)),

        "rolloff": float(np.mean(rolloff)),

        "zcr": float(np.mean(zcr))

    },

    "speech": {

        "rate": speaking_rate

    },

    "mfcc": mfcc_mean,

    "chroma": chroma_mean

}

with open("voices/rocky_profile.json","w") as f:

    json.dump(profile,f,indent=4)

print("Voice profile saved.")