import numpy as np
import librosa
import torch


class AudioProcessor:

    def __init__(self, profile):

        self.profile = profile

    def process(
        self,
        audio,
        sample_rate=24000,
    ):

        # Torch Tensor -> NumPy
        if isinstance(audio, torch.Tensor):

            audio = (
                audio.detach()
                     .cpu()
                     .numpy()
            )

        audio = audio.astype(np.float32)

        audio = self.apply_pitch(
            audio,
            sample_rate,
        )

        audio = self.apply_gain(
            audio,
        )

        audio = self.apply_eq(
            audio,
            sample_rate,
        )

        # Hindari clipping
        peak = np.max(np.abs(audio))

        if peak > 1.0:
            audio = audio / peak

        return audio.astype(np.float32)

    def apply_pitch(
        self,
        audio,
        sample_rate,
    ):

        shift = self.profile.pitch

        if shift == 0:
            return audio

        print(f"[Audio] Pitch Shift : {shift}")

        return librosa.effects.pitch_shift(
            y=audio,
            sr=sample_rate,
            n_steps=shift,
        )

    def apply_gain(
        self,
        audio,
    ):

        gain_db = self.profile.gain

        if gain_db == 0:
            return audio

        print(f"[Audio] Gain : {gain_db} dB")

        gain = 10 ** (gain_db / 20)

        return audio * gain

    def apply_eq(
        self,
        audio,
        sample_rate,
    ):

        eq = self.profile.eq

        bass = eq.get(
            "bass",
            eq.get("low", 0),
        )

        treble = eq.get(
            "treble",
            eq.get("high", 0),
        )

        if bass == 0 and treble == 0:
            return audio

        print("[Audio] EQ")

        fft = np.fft.rfft(audio)

        freq = np.fft.rfftfreq(
            len(audio),
            d=1.0 / sample_rate,
        )

        # Boost Bass
        if bass != 0:

            fft[freq < 250] *= (
                10 ** (bass / 20)
            )

        # Boost / Cut Treble
        if treble != 0:

            fft[freq > 4000] *= (
                10 ** (treble / 20)
            )

        audio = np.fft.irfft(
            fft,
            n=len(audio),
        )

        return audio.astype(np.float32)