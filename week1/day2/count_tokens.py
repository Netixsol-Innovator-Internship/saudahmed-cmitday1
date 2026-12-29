"""Tasks 2, 3 and 5: count tokens in every sentence with two models.

Run: python -m day2.count_tokens
"""
import pandas as pd

from day2.tokenizers_setup import ENCODERS, count_tokens

FORMS = ["english", "roman_urdu", "urdu"]
INPUTS = {
    "sample": "day2/sample_sentences.csv",
    "business": "day2/business_sentences.csv",
}
OUTPUT = "day2/my_token_counts.csv"


def build_counts():
    rows = []
    for name, path in INPUTS.items():
        for _, sentence in pd.read_csv(path).iterrows():
            for form in FORMS:
                text = sentence[form]
                row = {
                    "set": name,
                    "id": sentence["id"],
                    "form": form,
                    "text": text,
                    "characters": len(text),
                }
                for model in ENCODERS:
                    row[f"{model}_tokens"] = count_tokens(text, model)
                rows.append(row)
    return pd.DataFrame(rows)


def summarise(counts):
    columns = [f"{model}_tokens" for model in ENCODERS]
    return counts.groupby(["set", "form"], sort=False)[columns].agg(["sum", "mean"])


if __name__ == "__main__":
    counts = build_counts()
    # utf-8-sig lets Excel show Urdu correctly
    counts.to_csv(OUTPUT, index=False, encoding="utf-8-sig")
    print(summarise(counts).to_string())
    print("Saved", OUTPUT)
