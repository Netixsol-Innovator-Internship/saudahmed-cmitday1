"""Task 4: compare 4 Roman Urdu words, each with 3 spellings.

Run: python -m day2.compare_spellings
"""
import pandas as pd

from day2.tokenizers_setup import ENCODERS, count_tokens, show_pieces

OUTPUT = "day2/spelling_comparison.csv"


def build_comparison():
    rows = []
    for _, word in pd.read_csv("day2/spellings.csv").iterrows():
        for column in ["spelling_1", "spelling_2", "spelling_3"]:
            spelling = word[column]
            row = {"meaning": word["meaning"], "spelling": spelling}
            for model in ENCODERS:
                row[f"{model}_tokens"] = count_tokens(spelling, model)
                row[f"{model}_pieces"] = show_pieces(spelling, model)
            rows.append(row)
    return pd.DataFrame(rows)


if __name__ == "__main__":
    table = build_comparison()
    table.to_csv(OUTPUT, index=False, encoding="utf-8-sig")
    print(table.to_string(index=False))
    print("Saved", OUTPUT)
