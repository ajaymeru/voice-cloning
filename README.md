# Voice Cloning (IndicF5)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ajaymeru/voice-cloning/blob/main/IndicF5_Colab.ipynb)

Zero-shot voice cloning and Telugu text-to-speech (TTS) generation using [`ai4bharat/IndicF5`](https://huggingface.co/ai4bharat/IndicF5).

## Project Structure

```text
.
├── IndicF5_Colab.ipynb  # Ready-to-run Google Colab notebook (recommended for GPU)
├── generate.py          # Generates cloned speech from a reference audio prompt and text
├── test_model.py        # Verifies that ai4bharat/IndicF5 downloads and loads properly
├── prompts/
│   └── ref_audio.wav    # Reference voice audio sample
└── outputs/
    └── generated.wav    # Generated output audio (24 kHz WAV)
```

## Run on Google Colab (Recommended)

If running locally on CPU is slow or heats up your system, run the project on a free Colab GPU instead:

1. Click **[Open In Colab](https://colab.research.google.com/github/ajaymeru/voice-cloning/blob/main/IndicF5_Colab.ipynb)** to open `IndicF5_Colab.ipynb`.
2. In Colab, go to **Runtime → Change runtime type** and select **T4 GPU**.
3. Run the cells in order:
   - Clone the repository and install dependencies
   - Sign in to Hugging Face (either save `HF_TOKEN` in Colab **Secrets** or paste your token when prompted)
   - Run `generate.py` (or customize `ref_text`, `gen_text`, and upload your own `.wav` voice) and play/download the generated `.wav` file

## Prerequisites

- Python 3.11+ (tested with Python 3.11.9)
- Git installed (for cloning/pushing to GitHub; sign in via Git Credential Manager or a GitHub Personal Access Token if pushing changes)
- A [Hugging Face](https://huggingface.co/) account with access granted to [`ai4bharat/IndicF5`](https://huggingface.co/ai4bharat/IndicF5)
- Internet access on the first run to download the model weights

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

4. **Sign in to Hugging Face and add your access token (required before first run):**

   - Open [`ai4bharat/IndicF5`](https://huggingface.co/ai4bharat/IndicF5), sign in to your Hugging Face account, and accept/request access to the model.
   - Go to [Hugging Face Access Tokens](https://huggingface.co/settings/tokens) and generate a **Read** token.
   - With your virtual environment activated, log in from the terminal and paste your token when prompted:

     ```bash
     huggingface-cli login
     ```

     *(Alternatively, set `HF_TOKEN` in your terminal session: `set HF_TOKEN=your_token_here` in CMD or `$env:HF_TOKEN="your_token_here"` in PowerShell.)*

   > **Security note:** Never paste or commit Hugging Face or GitHub tokens directly into code or files pushed to GitHub.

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

## Notes

- **TorchAudio Workaround:** `generate.py` overrides `torchaudio.load` with a `soundfile`-based loader (`load_audio`) to avoid TorchCodec dependency errors in newer `torchaudio` versions.
- **First Run:** Downloading the model weights on the first run may take a few minutes depending on your connection speed.
