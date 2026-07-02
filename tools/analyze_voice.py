#!/usr/bin/env python3

import argparse
import json
from pathlib import Path

import librosa
import numpy as np
import parselmouth


def analyze_pitch(sound):

    pitch = sound.to_pitch()

    values = pitch.selected_array["frequency"]

    values = values[values > 0]

    if len(values) == 0:
        return {}

    return {
        "mean_hz": float(np.mean(values)),
        "median_hz": float(np.median(values)),
        "min_hz": float(np.min(values)),
        "max_hz": float(np.max(values)),
        "std_hz": float(np.std(values)),
    }


def analyze_energy(y):

    rms = librosa.feature.rms(y=y)[0]

    peak = np.max(np.abs(y))

    peak_db = librosa.amplitude_to_db(
        np.array([peak]),
        ref=1.0,
    )[0]

    return {
        "rms": float(np.mean(rms)),
        "peak_db": float(peak_db),
    }


def analyze_spectral(y, sr):

    centroid = librosa.feature.spectral_centroid(
        y=y,
        sr=sr,
    )

    bandwidth = librosa.feature.spectral_bandwidth(
        y=y,
        sr=sr,
    )

    rolloff = librosa.feature.spectral_rolloff(
        y=y,
        sr=sr,
    )

    zcr = librosa.feature.zero_crossing_rate(
        y
    )

    return {
        "centroid": float(np.mean(centroid)),
        "bandwidth": float(np.mean(bandwidth)),
        "rolloff": float(np.mean(rolloff)),
        "zcr": float(np.mean(zcr)),
    }


def analyze_mfcc(y, sr):

    mfcc = librosa.feature.mfcc(
        y=y,
        sr=sr,
        n_mfcc=13,
    )

    return {
        "mean": np.mean(
            mfcc,
            axis=1,
        ).tolist()
    }


def recommend(profile):

    pitch = profile["pitch"]["mean_hz"]

    pitch_shift = 0

    if pitch > 150:
        pitch_shift = -4

    elif pitch > 130:
        pitch_shift = -2

    elif pitch < 90:
        pitch_shift = 2

    return {
        "recommended_pitch_shift": pitch_shift,
        "recommended_speed": 0.95,
        "recommended_gain_db": 0,
        "recommended_eq": {
            "bass": 3,
            "mid": 0,
            "treble": -1,
        },
    }


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "input",
        help="voice wav",
    )

    args = parser.parse_args()

    wav = Path(args.input)

    y, sr = librosa.load(
        wav,
        sr=None,
    )

    sound = parselmouth.Sound(
        str(wav)
    )

    profile = {
        "name": wav.stem,
        "sample_rate": sr,
        "duration": librosa.get_duration(
            y=y,
            sr=sr,
        ),
        "pitch": analyze_pitch(sound),
        "energy": analyze_energy(y),
        "speech": {
            "tempo": float(
                librosa.beat.tempo(
                    y=y,
                    sr=sr,
                )[0]
            )
        },
        "spectral": analyze_spectral(
            y,
            sr,
        ),
        "mfcc": analyze_mfcc(
            y,
            sr,
        ),
    }

    profile["voice_style"] = recommend(
        profile
    )

    output = wav.with_suffix(".json")

    with open(
        output,
        "w",
        encoding="utf8",
    ) as f:

        json.dump(
            profile,
            f,
            indent=2,
            ensure_ascii=False,
        )

    print("\nVoice Profile")
    print("=" * 50)

    print(json.dumps(
        profile,
        indent=2,
        ensure_ascii=False,
    ))

    print(f"\nSaved -> {output}")


if __name__ == "__main__":
    main()