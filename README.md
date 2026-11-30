# Voice Cloning (IndicF5)

Local zero-shot voice cloning and Telugu text-to-speech (TTS) generation using [`ai4bharat/IndicF5`](https://huggingface.co/ai4bharat/IndicF5).

## Project Structure

```text
.
├── generate.py          # Generates cloned speech from a reference audio prompt and text
├── test_model.py        # Verifies that ai4bharat/IndicF5 downloads and loads properly
├── prompts/
│   └── ref_audio.wav    # Reference voice audio sample
└── outputs/
    └── generated.wav    # Generated output audio (24 kHz WAV)
```

## Prerequisites

- Python 3.11+ (tested with Python 3.11.9)
- Internet access on the first run to download `ai4bharat/IndicF5` from Hugging Face (make sure you have accepted the model terms/access on Hugging Face and logged in via `huggingface-cli login` if required)

## Setup

1. **Clone the repository:**

   ```bash
   git clone https://github.com/ajaymeru/voice-cloning.git
   cd voice-cloning
   ```

2. **Create and activate a virtual environment:**

   On Windows (CMD):
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

   On Windows (PowerShell):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   On macOS/Linux:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install torch torchaudio transformers soundfile numpy accelerate vocos f5-tts
   ```

## Usage

### 1. Test Model Loading (Optional)

Verify that the `ai4bharat/IndicF5` model downloads and initializes without errors:

```bash
python test_model.py
```

### 2. Prepare Your Reference Audio & Text

1. Place your reference voice `.wav` file at `prompts/ref_audio.wav` (or update `ref_audio_path` in `generate.py`).
2. Open `generate.py` and edit:
   - `ref_text`: The exact transcript of what is spoken in `prompts/ref_audio.wav`.
   - `gen_text`: The target text you want to synthesize in the cloned voice.

### 3. Generate Audio

Run the generation script:

```bash
python generate.py
```

The synthesized audio is saved to `outputs/generated.wav` at a `24000` Hz sample rate.

### Quick Run (Windows CMD)

Whenever you open a new Command Prompt (CMD), copy and paste these three commands (update the folder path if your project is in a different location):

```cmd
cd /d C:\Users\ajaym\Documents\Videos\IndicF5Project
venv\Scripts\activate
python generate.py
```

## Notes

- **TorchAudio Workaround:** `generate.py` overrides `torchaudio.load` with a `soundfile`-based loader (`load_audio`) to avoid TorchCodec dependency errors in newer `torchaudio` versions.
- **First Run:** Downloading the model weights on the first run may take a few minutes depending on your connection speed.
