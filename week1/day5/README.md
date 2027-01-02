# Capstone 1: Qwen3.5-2B vs Qwen3.5-4B

I compared two open source models on 20 customer questions for an imaginary computer repair and cyber security shop in Pakistan. The questions are in English, Roman Urdu and Urdu, and I scored all 40 answers by hand.

## Final result

| Measure | Qwen3.5-2B | Qwen3.5-4B |
|---|---|---|
| Total score (out of 40) | 18 | **34** |
| English average (out of 2) | 1.25 | **1.50** |
| Roman Urdu average (out of 2) | 0.83 | **1.67** |
| Urdu average (out of 2) | 0.50 | **2.00** |
| Average answer time (s) | **4.04** | 5.29 |
| Tokens per second | **21.0** | 16.3 |
| Peak GPU memory, both GPUs (GB) | **4.47** | 9.16 |

Bold shows the better result.

**My choice: Qwen3.5-4B.** It scored higher in all three languages. It is slower and uses about twice the GPU memory. See [my recommendation](recommendation.md).

## Same settings for both models

| Setting | Value |
|---|---|
| System prompt | The same for both models |
| Temperature | 0 |
| Token limit | 200 |
| Seed | 42 |
| Library | transformers 5.27.1 |
| GPU | Kaggle T4 x2 |

## How to run the notebook
1. Import `capstone_notebook.ipynb` into [Kaggle](https://www.kaggle.com).
2. In **Settings**, choose **GPU T4 x2** and turn the internet on.
3. Choose **Run > Restart & clear cell outputs**, then **Run All**.
4. Wait for "Saved 40 answers. None cut off."
5. Download `answers_40.csv` and `speed_memory.csv` into this folder.

To build the comparison table, run this in the `week1` folder:

```powershell
python -m day5.comparison
```

It stops and lists any answer that is different from the one I scored.

## Files

| File | What it is |
|---|---|
| `capstone_notebook.ipynb` | Asks both models the 20 questions and measures speed and memory |
| `answers_40.csv` | The 40 answers and their times, copied from the notebook's output |
| `speed_memory.csv` | Speed and memory for each model, copied from the notebook's output |
| `score_sheet.xlsx` | My rules, 40 scores and reasons |
| `comparison.py` | Builds `comparison_table.csv` |
| `recommendation.md` | My choice and five failures |
| `presentation.pptx` | Slides for the 5-minute talk |
| `feedback.md` | Feedback I received from 2 interns, and a review of my own work |
| `day5.md` | Where I used AI |
| `screenshots/` | Proof of the run |

## Screenshots

| Screenshot | What it shows |
|---|---|
| [Model running](screenshots/Model%20running.png) | The model downloading and loading on Kaggle |
| [Non cutoff questions](screenshots/Non%20cutoff%20questions.png) | 40 answers saved, none cut off |
| [Answer comparison](screenshots/answer%20comparison.png) | Both answers side by side |
| [Comparison](screenshots/Comparison.png) | Speed and memory |
| [Hamza feedback](screenshots/Hamza%20feedback.png) | Hamza's feedback to me, and my feedback to Hamza |

## Limits
- One person scored the answers, so someone else might score a few differently.
- A few answers changed between runs, even at temperature 0. The scores are for the answers saved here.
- The models were not given the shop's prices, warranty rules or repair records.
