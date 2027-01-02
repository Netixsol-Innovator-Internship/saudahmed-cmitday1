"""Task 7: a fault planted on purpose, and its fix.

Fault: a wrong model name, so Hugging Face cannot find the model.

Run from week1:
    python -m day3.planted_fault broken
    python -m day3.planted_fault fixed
"""
import sys

from transformers import AutoTokenizer

NAMES = {
    "broken": "Qwen/Qwen3.5-2B-Chat",  # planted fault: this name does not exist
    "fixed": "Qwen/Qwen3.5-2B",
}

if __name__ == "__main__":
    name = NAMES[sys.argv[1]]
    print("Loading", name)
    tokenizer = AutoTokenizer.from_pretrained(name)
    print("Loaded. Test tokens:", tokenizer.encode("Hello shop"))
