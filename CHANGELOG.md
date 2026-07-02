# Changelog

## 2026-07-02

### Added

- Faster Whisper
- WebRTC VAD
- OpenClaw API
- Session Memory
- Voice Analyzer
- Voice Profile
- Kokoro TTS
- Audio Player
- Audio Processor

### Changed

- Refactor project structure
- Separate TTS Engine
- Separate Voice Profile
- Move Audio Processing into dedicated module

### Removed

- Chatterbox sebagai default TTS
- Sampling-based voice generation

### Notes

Rocky sekarang menggunakan arsitektur modular sehingga engine TTS dapat diganti tanpa mengubah kode utama.