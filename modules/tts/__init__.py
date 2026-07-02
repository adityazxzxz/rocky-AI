from config import TTS_ENGINE, VOICE_PROFILE

if TTS_ENGINE == "kokoro":

    from modules.tts.kokoro import KokoroEngine

    engine = KokoroEngine(VOICE_PROFILE)

elif TTS_ENGINE == "chatterbox":

    from modules.tts.chatterbox import ChatterboxEngine

    engine = ChatterboxEngine()

else:

    raise RuntimeError("Unknown TTS Engine")