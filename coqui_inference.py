from TTS.api import TTS

# Use CPU (safe for your system)
device = "cpu"

# Load a stable VITS model (grapheme-based, no phonemizer pain)
tts = TTS(
    model_name="tts_models/en/vctk/vits",
    progress_bar=False,
    gpu=False
)

text = (
    "Hello. Thank you for contacting customer support. "
    "I will be happy to assist you with your request today."
)

# Generate audio
tts.tts_to_file(
    text=text,
    file_path="output.wav",
    speaker="p225"
)

print("Saved output.wav")
