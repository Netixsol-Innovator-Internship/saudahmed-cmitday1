import pandas as pd

from day2.compare_spellings import build_comparison
from day2.count_tokens import FORMS, INPUTS, build_counts
from day2.daily_tokens import build_calculation, daily_total


def test_inputs_have_ten_complete_sentences():
    for path in INPUTS.values():
        sentences = pd.read_csv(path)
        assert len(sentences) == 10
        assert sentences[FORMS].notna().all().all()


def test_urdu_column_uses_urdu_script():
    for path in INPUTS.values():
        for text in pd.read_csv(path)["urdu"]:
            assert not any("a" <= letter.lower() <= "z" for letter in text)


def test_saved_counts_match_fresh_counts():
    saved = pd.read_csv("day2/my_token_counts.csv")
    pd.testing.assert_frame_equal(saved, build_counts())


def test_spelling_table_has_four_words_with_three_spellings():
    table = build_comparison()
    assert table.groupby("meaning")["spelling"].nunique().tolist() == [3, 3, 3, 3]
    pd.testing.assert_frame_equal(pd.read_csv("day2/spelling_comparison.csv"), table)


def test_daily_total():
    # (50 + 10) * 200 = 12,000 in; 30 * 200 = 6,000 out
    assert daily_total(50, 10, 30) == (12000, 6000, 18000)


def test_saved_daily_calculation_matches():
    saved = pd.read_csv("day2/daily_token_calculation.csv")
    pd.testing.assert_frame_equal(saved, build_calculation())


def test_five_predictions_for_each_of_three_prompts():
    table = pd.read_csv("day2/next_word_predictions.csv")
    assert table.groupby("prompt").size().tolist() == [5, 5, 5]
    for _, group in table.groupby("prompt"):
        assert group["probability_percent"].is_monotonic_decreasing
