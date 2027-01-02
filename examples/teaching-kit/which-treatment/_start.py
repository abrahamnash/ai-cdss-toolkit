"""The "Which treatment?" starting kit. Start with README.md, then kit.json."""
from . import layer1_base, layer2_xai, layer3_words, proof
from .kit import Kit
from .data import make_patients
from .screen import card, connect
