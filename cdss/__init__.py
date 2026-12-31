"""Three-layer clinical decision support: a readable model, a structured explanation, a checked plain-language note."""
from .model import RiskModel
from .explain import explain
from .language import write_note, build_prompt
from .check import check_note
from . import translate
__all__ = ["RiskModel", "explain", "write_note", "build_prompt", "check_note", "translate"]
