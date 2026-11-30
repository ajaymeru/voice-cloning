
from transformers import AutoModel

print("Loading IndicF5 model...")
print("The first run may take time to download model files.")

model = AutoModel.from_pretrained(
    "ai4bharat/IndicF5",
    trust_remote_code=True
)

print("\nIndicF5 model loaded successfully!")
