from pathlib import Path

# ===================================================
# Rocky API
# ===================================================

ROCKY_API = "http://12.12.12.254:9000/rocky/chat"

# ===================================================
# Audio
# ===================================================

AUDIO_DIR = Path("audio")
AUDIO_DIR.mkdir(exist_ok=True)

INPUT_AUDIO = AUDIO_DIR / "input.wav"

VOICE_SAMPLE = Path("voices/rocky.wav")
VOICE_PROFILE = Path("voices/rocky.json")

# ===================================================
# Whisper
# ===================================================

WHISPER_MODEL = "base"

# ===================================================
# Recording
# ===================================================

SAMPLE_RATE = 16000
CHANNELS = 1
RECORD_SECONDS = 5

# ===================================================
# Voice
# ===================================================

TTS_ENGINE = "kokoro"

# ===================================================
# Voice Activity Detection (VAD)
# ===================================================

FRAME_DURATION_MS = 30

# 0 = paling sensitif
# 3 = paling ketat
VAD_MODE = 2

# Berapa lama diam sebelum dianggap selesai bicara
VAD_SILENCE_FRAMES = 20

VOICE_PROFILE = "voices/rocky.json"