from modules.api import chat
from modules.logger import log
from audio.vad import listen
from audio.whisper import transcribe
from modules.display import show
from modules.state import State
from modules.session import add

from modules.voice import VoiceProfile
# from modules.tts_old import TTS
from modules.tts import engine

from config import VOICE_PROFILE


voice = VoiceProfile.load(
    VOICE_PROFILE
)


print("Voice Profile")
print(f"Pitch : {voice.get('voice_style.recommended_pitch_shift')}")
print(f"Speed : {voice.get('voice_style.recommended_speed')}")
print(f"Gain  : {voice.get('voice_style.recommended_gain_db')}")


def main():

    while True:

        show(State.LISTENING)

        audio = listen()

        text = transcribe(audio)

        if not text:
            continue

        log("USER", text)
        add("user", text)

        show(State.THINKING)

        result = chat(text)

        if not result["success"]:

            show(State.ERROR)

            print(result["reply"])

            continue

        reply = result["reply"]

        log("ROCKY", reply)
        add("assistant", reply)

        show(State.SPEAKING)

        # tts.speak(reply)
        engine.speak(reply)


if __name__ == "__main__":
    main()