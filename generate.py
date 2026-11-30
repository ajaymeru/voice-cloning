

import os
import time
import torch
import torchaudio
import numpy as np
import soundfile as sf
from transformers import AutoModel

# Fix TorchCodec dependency issue
def load_audio(filepath, *args, **kwargs):
    audio, sample_rate = sf.read(
        filepath,
        dtype="float32",
        always_2d=True
    )

    audio = torch.from_numpy(audio.T.copy())

    return audio, sample_rate

# Override TorchAudio loading function
torchaudio.load = load_audio

print("TorchAudio workaround applied successfully!")


os.makedirs("outputs", exist_ok=True)

print("Loading IndicF5 model...")

model = AutoModel.from_pretrained(
    "ai4bharat/IndicF5",
    trust_remote_code=True
)

print("Model loaded successfully!")

# Reference voice
ref_audio_path = "prompts/ref_audio.wav"

# Replace this with the exact words spoken in your reference audio
ref_text = "ఇద్దరు అబ్బాయిలు రోడ్డు మీద నడుచుకుంటూ వెళ్తున్నారు. వెళ్లే దారిలో రోడ్డు మీద ఒక నిమ్మకాయ పసుపు కుంకుమలు పడున్నాయి. అనుకోకుండా ఇద్దరు అబ్బాయిలు ఆ నిమ్మకాయ మీద నుంచి నడుచుకుంటూ వెళ్లినారు. ఒకడేమో దాన్ని చూసి కూడా చూడనట్టు పట్టించుకోకుండా వెళ్ళిపోయిండు."

# New Telugu audio to generate
gen_text = """
ఇద్దరు అబ్బాయిలు అలా ముందుకు నడుచుకుంటూ వెళ్లిపోతున్నారు. అయితే, రెండో అబ్బాయి మాత్రం ఆ నిమ్మకాయ, పసుపు, కుంకుమలను తొక్కిన విషయం గుర్తొచ్చి వెనక్కి తిరిగి చూసిండు.

అక్కడ ఏదో వింతగా కనిపించింది. రోడ్డుపై పడున్న నిమ్మకాయ దగ్గర ఎవరో నిలబడి ఉన్నట్టుగా అనిపించింది. కానీ, చుట్టూ చూస్తే ఎవ్వరూ లేరు.

అది చూసి కొంచెం భయపడిన అతను, తన స్నేహితుడిని పిలిచి...

"రేయ్.. ఒక్కసారి వెనక్కి చూడు. అక్కడ ఎవరో ఉన్నట్టుంది!" అని అన్నాడు.

అప్పుడు మొదటి అబ్బాయి నవ్వుతూ, "అవేం ఉండవురా.. రాత్రి పూట నీకు భయమేస్తుంది. పద పోదాం!" అని ముందుకు నడిచాడు.

కానీ, కొద్దిసేపటికే వాళ్లిద్దరికీ వెనక నుంచి ఎవరో నడుస్తున్న శబ్దం వినిపించింది...

టప్... టప్... టప్...

వాళ్లు ఆగితే ఆ శబ్దం కూడా ఆగిపోయింది.

వాళ్లు మళ్లీ నడిస్తే... ఆ శబ్దం మళ్లీ మొదలైంది.

అప్పుడే వెనక నుంచి ఒక ఆడ గొంతు వినిపించింది...

"నన్ను తొక్కి వెళ్లిన వాళ్లెవరు...?
"""

print("Generating Telugu audio...")
start_time = time.time()

audio = model(
    gen_text.strip(),
    ref_audio_path=ref_audio_path,
    ref_text=ref_text
)

if audio.dtype == np.int16:
    audio = audio.astype(np.float32) / 32768.0

output_path = "outputs/generated.wav"

sf.write(
    output_path,
    np.array(audio, dtype=np.float32),
    samplerate=24000
)

print("Audio generated successfully!")
print("Saved to:", output_path)
print("Time taken:", round(time.time() - start_time, 2), "seconds")
