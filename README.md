# Rocky AI Assistant

Rocky adalah AI Assistant offline yang dibangun menggunakan Python, Faster Whisper, OpenClaw, dan Kokoro TTS.

Tujuan utama Rocky adalah menjadi AI Assistant pribadi yang dapat berjalan secara lokal, cepat, modular, dan mudah dikembangkan.

## Fitur

- Voice Activity Detection (VAD)
- Faster Whisper Speech-to-Text
- OpenClaw Gateway
- Kokoro Text-to-Speech
- Voice Profile
- Audio Processing
- Modular Architecture

## Arsitektur

Microphone

↓

VAD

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

## Menjalankan

```bash
python main.py
```

## Struktur Project

```
audio/
modules/
voices/
tools/

config.py
main.py
```

## Status

Lihat PROJECT_STATUS.md