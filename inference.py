import sys
import torch
from scipy.io.wavfile import write

sys.path.append("./vits")

from models import SynthesizerTrn
from text import text_to_sequence

device = "cpu"

model = SynthesizerTrn(
    n_vocab=256,
    spec_channels=513,
    segment_size=8192,
    inter_channels=192,
    hidden_channels=192,
    filter_channels=768,
    n_heads=2,
    n_layers=6,
    kernel_size=3,
    p_dropout=0.1,
    resblock="1",
    resblock_kernel_sizes=[3, 7, 11],
    resblock_dilation_sizes=[[1, 3, 5]] * 3,
    upsample_rates=[8, 8, 2, 2],
    upsample_initial_channel=512,
    upsample_kernel_sizes=[16, 16, 4, 4],
    n_speakers=0
).to(device)

state_dict = torch.load("models/pretrained_vctk.pth", map_location=device)
model.load_state_dict(state_dict, strict=False)
model.eval()

text = (
    "Hello. Thank you for contacting customer support. "
    "I will be happy to assist you with your request today."
)

sequence = torch.LongTensor(
    text_to_sequence(text, ["english_cleaners"])
).unsqueeze(0)
sequence_lengths = torch.LongTensor([sequence.size(1)])

with torch.no_grad():
    audio = model.infer(
        sequence,
        sequence_lengths,
        noise_scale=0.667,
        noise_scale_w=0.8,
        length_scale=1.0
    )[0][0, 0].cpu().numpy()

import numpy as np

# Normalize audio
audio = audio / np.max(np.abs(audio))  

# Convert to int16
audio_int16 = (audio * 32767).astype(np.int16)

# Save
write("output.wav", 22050, audio_int16)
print("Saved output.wav")
