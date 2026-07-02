import json


class VoiceProfile:

    def __init__(self, profile):
        self.profile = profile

    @classmethod
    def load(cls, filename):
        with open(filename, "r", encoding="utf8") as f:
            return cls(json.load(f))

    def get(self, key, default=None):

        value = self.profile

        for part in key.split("."):

            if not isinstance(value, dict):
                return default

            value = value.get(part)

            if value is None:
                return default

        return value

    @property
    def pitch(self):
        return self.get(
            "voice_style.recommended_pitch_shift",
            0,
        )

    @property
    def speed(self):
        return self.get(
            "voice_style.recommended_speed",
            1.0,
        )

    @property
    def gain(self):
        return self.get(
            "voice_style.recommended_gain_db",
            0,
        )

    @property
    def eq(self):
        return self.get(
            "voice_style.recommended_eq",
            {},
        )

    def info(self):

        print()
        print("=" * 50)
        print("VOICE PROFILE")
        print("=" * 50)

        print(f"Pitch : {self.pitch}")
        print(f"Speed : {self.speed}")
        print(f"Gain  : {self.gain}")
        print(f"EQ    : {self.eq}")

        print("=" * 50)