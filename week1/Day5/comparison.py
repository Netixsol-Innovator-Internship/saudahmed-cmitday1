"""Build the comparison table from the notebook results and my score sheet."""

from pathlib import Path

import pandas as pd

FOLDER = Path(__file__).parent
LANGUAGES = ["English", "Roman Urdu", "Urdu"]


def load_scores(path):
    """Read my 40 scores from the Excel score sheet."""
    scores = pd.read_excel(path, sheet_name="Scores")
    scores = scores.rename(columns={"No.": "id", "Language": "language", "Model": "model",
                                    "Answer": "answer", "Score": "score"})
    if len(scores) != 40 or not scores["score"].isin([0, 1, 2]).all():
        raise ValueError("The score sheet needs 40 scores of 0, 1 or 2.")
    return scores


def changed_answers(scores, answers):
    """List the answers that are different from the ones I scored."""
    both = scores.merge(answers, on=["model", "id"], suffixes=("_scored", "_new"))
    if len(both) != 40:
        raise ValueError("The score sheet and the notebook do not have the same 40 answers.")
    scored = both["answer_scored"].str.split().str.join(" ")
    new = both["answer_new"].str.split().str.join(" ")
    return both.loc[scored != new, ["model", "id"]]


def build_table(scores, speed_memory):
    """Put quality, speed and memory in one table, with one column for each model."""
    by_model = scores.groupby("model")["score"]
    by_language = scores.groupby(["language", "model"])["score"].mean().unstack()
    table = {"Total score (out of 40)": by_model.sum()}
    for language in LANGUAGES:
        table[f"Average score, {language} (out of 2)"] = by_language.loc[language].round(2)
    table["Average answer time (s)"] = speed_memory["average_seconds"]
    table["Tokens per second"] = speed_memory["tokens_per_second"]
    table["Peak GPU memory (GB)"] = speed_memory["peak_gpu_gb"]
    return pd.DataFrame(table).T


def main():
    scores = load_scores(FOLDER / "score_sheet.xlsx")
    answers = pd.read_csv(FOLDER / "answers_40.csv")
    speed_memory = pd.read_csv(FOLDER / "speed_memory.csv", index_col="model")

    changed = changed_answers(scores, answers)
    if len(changed):
        print("Score these answers again, because they changed:")
        print(changed.to_string(index=False))
        return

    table = build_table(scores, speed_memory)
    table.to_csv(FOLDER / "comparison_table.csv", index_label="measure")
    print(table.to_string())


if __name__ == "__main__":
    main()
