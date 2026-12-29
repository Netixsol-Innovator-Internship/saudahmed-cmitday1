"""The two tokenizers compared in Day 2."""
import tiktoken
from transformers import AutoTokenizer

QWEN_NAME = "Qwen/Qwen2-0.5B-Instruct"

_gpt = tiktoken.get_encoding("o200k_base")  # used by GPT-4o and GPT-4o mini
_qwen = AutoTokenizer.from_pretrained(QWEN_NAME)

# Column name -> function that turns text into a list of token ids
ENCODERS = {
    "gpt4o": lambda text: _gpt.encode(text),
    "qwen2": lambda text: _qwen.encode(text, add_special_tokens=False),
}


def count_tokens(text, model):
    return len(ENCODERS[model](text))


def show_pieces(text, model):
    """Return the token pieces of Latin-script text, separated by ' | '."""
    decode = _gpt.decode if model == "gpt4o" else _qwen.decode
    return " | ".join(decode([token]) for token in ENCODERS[model](text))
