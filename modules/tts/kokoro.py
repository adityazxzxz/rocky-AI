from kokoro import KPipeline
import sounddevice as sd

from modules.voice import VoiceProfile
from audio.processor import AudioProcessor
from audio.player import AudioPlayer


class KokoroEngine:

    def __init__(self, profile_path):

        self.profile = VoiceProfile.load(profile_path)

        print("Loading Kokoro...")

        self.pipeline = KPipeline(
            lang_code="a"
        )

        self.processor = AudioProcessor(
            self.profile
        )

        self.player = AudioPlayer()

        print("Kokoro Ready")

    def speak(self, text):

        speed = self.profile.get(
            "voice_style.recommended_speed",
            1.0
        )

        pitch = self.profile.get(
            "voice_style.recommended_pitch_shift",
            0
        )

        gain = self.profile.get(
            "voice_style.recommended_gain_db",
            0
        )

        eq = self.profile.get(
            "voice_style.recommended_eq",
            {}
        )

        print()

        print("=" * 50)

        voice = self.profile.get(
            "voice_style.kokoro_voice",
            "af_heart"
        )

        print("ROCKY PROFILE")

        print("=" * 50)

        print(f"Voice : {voice}")
        print(f"Speed : {speed}")
        print(f"Pitch : {pitch}")
        print(f"Gain  : {gain}")
        print(f"EQ    : {eq}")

        print("=" * 50)

        generator = self.pipeline(
            text=text,
            voice=voice,
            speed=speed
        )

        for _, _, audio in generator:

            print(type(audio))
            print(audio.shape)
            print(audio.dtype)
            print(audio.min(), audio.max())

            audio = self.processor.process(
                audio,
                24000,
            )

            self.player.play(
                audio,
                24000,
            )