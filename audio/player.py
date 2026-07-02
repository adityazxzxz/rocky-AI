import sounddevice as sd


class AudioPlayer:

    def play(
        self,
        audio,
        sample_rate=24000,
    ):

        sd.play(audio, sample_rate)

        sd.wait()