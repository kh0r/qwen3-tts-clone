# Qwen3-TTS Voice Cloning

Voice cloning using [Qwen3-TTS](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base) with automatic transcription via [Whisper](https://huggingface.co/openai/whisper-large-v3).

## Features

- Voice cloning from reference audio
- Automatic transcription of reference audio using Whisper large-v3
- Optional microphone recording for reference audio
- Nix flake for reproducible development environment

## Requirements

- [Nix](https://nixos.org/download.html) with flakes enabled
- macOS with Apple Silicon (MPS) or Linux with CUDA

## Setup

```bash
# Enter the development shell
nix develop

# Or with direnv (recommended)
direnv allow

# Install Python dependencies
uv sync
```

## Usage

```bash
uv run python example.py
```

The script will:

1. Ask if you want to record from the microphone
   - If yes: Press Enter to start recording, Enter again to stop
   - If no: Uses existing `audio.wav` file
2. Transcribe the reference audio using Whisper
3. Generate cloned speech using Qwen3-TTS
4. Save output to `output_voice_clone.wav`

## Configuration

Edit `example.py` to change:

- `text`: The text to synthesize
- `language`: Target language (e.g., "German", "English")
- `ref_audio`: Path to reference audio file

## Project Structure

```
.
├── flake.nix          # Nix flake configuration
├── flake.lock         # Nix flake lock file
├── .envrc             # direnv configuration
├── pyproject.toml     # Python project configuration
├── example.py         # Main script
└── README.md
```

## License

MIT
