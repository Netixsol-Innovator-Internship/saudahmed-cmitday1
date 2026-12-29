"""Task 6: show the 5 most likely next words for 3 prompts.

The model scores tokens, not words, so two steps turn tokens into words:
1. Keep only tokens that begin with a space. Other tokens would add letters to
   the last word of the prompt instead of starting a new word.
2. Extend each token with the model's own best guesses until the word ends.
The probability is for the first token of the word, out of all tokens.

Run: python -m day2.next_words
"""
import pandas as pd
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from day2.tokenizers_setup import QWEN_NAME

PROMPTS = {
    "english": "To keep your account safe, use a strong",
    "roman_urdu": "Apna password kisi ko",
    "urdu": "اپنا پاس ورڈ کسی کو",
}
OUTPUT = "day2/next_word_predictions.csv"


def next_token_scores(model, ids):
    with torch.inference_mode():
        logits = model(torch.tensor([ids]), logits_to_keep=1).logits[0, -1]
    return torch.softmax(logits.float(), dim=-1)


def complete_word(model, tokenizer, prompt_ids, token_id, max_extra=6):
    """Add the most likely tokens until the next one would start a new word."""
    word_ids = [token_id]
    for _ in range(max_extra):
        best = int(next_token_scores(model, prompt_ids + word_ids).argmax())
        piece = tokenizer.decode([best])
        starts_new_word = not (piece[0].isalpha() or piece[0] == "\ufffd")
        if best in tokenizer.all_special_ids or starts_new_word:
            break
        word_ids.append(best)
    return tokenizer.decode(word_ids).strip()


def predict(model, tokenizer, prompt, top_k=5):
    ids = tokenizer.encode(prompt, add_special_tokens=False)
    scores = next_token_scores(model, ids)
    rows, seen = [], set()
    for token in scores.argsort(descending=True).tolist():
        text = tokenizer.decode([token])
        if not (text.startswith(" ") and text.strip()):
            continue
        word = complete_word(model, tokenizer, ids, token)
        if word in seen:
            continue
        seen.add(word)
        rows.append({
            "rank": len(rows) + 1,
            "next_word": word,
            "first_token": repr(text),
            "probability_percent": round(float(scores[token]) * 100, 2),
        })
        if len(rows) == top_k:
            return rows


if __name__ == "__main__":
    tokenizer = AutoTokenizer.from_pretrained(QWEN_NAME)
    model = AutoModelForCausalLM.from_pretrained(QWEN_NAME, dtype=torch.bfloat16)
    model.eval()
    rows = []
    for form, prompt in PROMPTS.items():
        for row in predict(model, tokenizer, prompt):
            rows.append({"form": form, "prompt": prompt, **row})
    table = pd.DataFrame(rows)
    table.to_csv(OUTPUT, index=False, encoding="utf-8-sig")
    print(table.to_string(index=False))
    print("Context limit:", model.config.max_position_embeddings, "tokens")
    print("Saved", OUTPUT)
