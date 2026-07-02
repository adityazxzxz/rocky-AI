# Rocky AI Assistant

## Current Phase

Phase 12

Migrasi Chatterbox menuju Kokoro

---

# Status

## Core

- [x] FastAPI Server
- [x] OpenClaw Integration
- [x] Faster Whisper
- [x] WebRTC VAD
- [x] Session Memory
- [x] Logging
- [x] Display State

---

## Voice

- [x] Kokoro TTS
- [x] Voice Profile
- [x] Voice Analyzer
- [x] Audio Player

---

## Audio Processor

- [x] Pitch Shift
- [x] Gain
- [x] Equalizer
- [ ] Formant Shift

---

## AI

- [x] OpenClaw API
- [ ] Memory
- [ ] Vision
- [ ] Tool Calling

---

## Wake Word

- [ ] Wake Word

---

## Raspberry Pi

- [x] OpenClaw Gateway
- [x] Docker
- [x] Telegram

---

# Folder Structure

```
rocky-client

audio/
modules/
voices/
tools/

config.py
main.py
```

---

# Voice Engine

Current Engine

Kokoro

Previous Engine

Chatterbox

---

# Voice Profile

```
voices/rocky.json
```

Digunakan oleh Audio Processor untuk mengatur

- Pitch
- Speed
- Gain
- EQ

---

# Current Pipeline

Microphone

↓

Voice Activity Detection

↓

Whisper

↓

OpenClaw

↓

Kokoro

↓

Audio Processor

↓

Speaker

---

# Next Target

- Formant Shift
- Wake Word
- Long Memory
- Vision
- Tool Calling
- Home Assistant Integration