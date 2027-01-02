# AI Engineering Practice – Week 1

Daily tasks from week 1: cleaning data, measuring how language models read text, running two open source models on a GPU, and scoring their answers by hand. Each day has its own folder with the code, the results and a report.

| Day | Topic | Main result | Report |
|---|---|---|---|
| 1 | Data cleaning and environment setup | 93 rows cleaned with no invalid dates | [day1.md](week1/day1/day1.md) |
| 2 | How an LLM reads text | Urdu needs up to 3.5 times as many tokens as English | [day2.md](week1/day2/day2.md) |
| 3 | Running open source models | Qwen3.5-2B was 1.4 times faster, but Qwen3.5-4B gave better answers | [day3_models.ipynb](week1/day3/day3_models.ipynb) |
| 4 | Finding model mistakes | Qwen3.5-4B scored 34 out of 40 and Qwen3.5-2B scored 18 | [day4.md](week1/day4/day4.md) |
| 5 | Capstone: choosing between two models | I chose Qwen3.5-4B: better in all three languages, but slower | [Day 5 README](week1/day5/README.md) |

## Results

### Day 1: Data cleaning
- Cleaned a private sample of 93 tweets with 7 columns: tidied the column names and text, converted the dates, and checked for duplicates and blank messages.
- A test showed that `03/04/2017` was being read with the day and month swapped. Setting the format to day/month/year fixed it.

### Day 2: Tokens in English, Roman Urdu and Urdu
Total tokens for the same 20 sentences:

| Tokenizer | English | Roman Urdu | Urdu |
|---|---|---|---|
| GPT-4o | 160 | 263 | 281 |
| Qwen2-0.5B | 161 | 287 | 567 |

- Spelling matters too: `malumat` is 2 tokens, but `maloomat` is 3.
- A shop that gets 200 messages a day would use about 20,300 tokens a day in English, and up to 37,400 in Urdu.

### Day 3: Two open source models
Both models answered the same 10 business questions with the same settings on a Kaggle T4 GPU.

| | Qwen3.5-2B | Qwen3.5-4B |
|---|---|---|
| Speed | 23.1 tokens per second | 16.8 tokens per second |
| Average answer time | 4.34 s | 5.31 s |
| Highest GPU memory | 4.47 GB | 9.16 GB |

- The 4B model is the better choice for a small shop, at low temperature and with a person checking its answers.
- Day 3 also has a [recovery log](week1/day3/recovery-log.md) and a [list of 10 prospect businesses](week1/day3/prospects.csv).

### Day 4: Scoring 40 answers
Both models answered 20 customer questions for a computer repair shop. Each answer was scored by hand from 0 to 2.

| | Qwen3.5-2B | Qwen3.5-4B | Out of |
|---|---|---|---|
| English | 10 | 12 | 16 |
| Roman Urdu | 5 | 10 | 12 |
| Urdu | 3 | 12 | 12 |
| **Total** | **18** | **34** | **40** |

- See [the scoring rules and why each answer got its score](week1/day4/scoring-guide.md) and the [capstone draft](week1/day4/capstone-draft.md).
- The [interview](week1/day4/interview-notes.md) is the question i asked from the owner of that business which is my colleague here.

### Day 5: Capstone, which model to choose
Both models answered the same 20 questions again in a fresh Kaggle session. All 40 answers matched the ones scored on Day 4, so the scores stayed the same.

| | Qwen3.5-2B | Qwen3.5-4B |
|---|---|---|
| Total score (out of 40) | 18 | **34** |
| Average answer time | **4.04 s** | 5.29 s |
| Tokens per second | **21.0** | 16.3 |
| Peak GPU memory | **4.47 GB** | 9.16 GB |

- See [the recommendation with five failures](week1/day5/recommendation.md), the [slides](week1/day5/presentation.pptx) and the [feedback](week1/day5/feedback.md).

## Folder guide

```
.vscode/                         VS Code settings and run tasks
requirements.txt                 Python packages to install
week1/
├── day1/
│   ├── day1.md                  Report
│   ├── clean_data.py            Cleaning functions
│   ├── run_cleaning.py          Cleans the dataset and saves the result
│   ├── inspect_data.py          Shows columns, missing values and duplicates
│   ├── test_clean_data.py       Tests for the cleaning functions
│   ├── recovery-log.md          Problems met and how they were fixed
│   ├── screenshots/             Screenshots of the work
│   └── data/                    Private dataset goes here (not on GitHub)
├── day2/
│   ├── day2.md                  Report
│   ├── prediction.md            Prediction written before counting
│   ├── *_sentences.csv          20 sentences in three forms
│   ├── count_tokens.py          Counts tokens       → my_token_counts.csv
│   ├── compare_spellings.py     Compares spellings  → spelling_comparison.csv
│   ├── next_words.py            Predicts next words → next_word_predictions.csv
│   ├── daily_tokens.py          Shop calculation    → daily_token_calculation.csv
│   └── test_day2.py             Tests for the results
├── day3/
│   ├── day3_models.ipynb        Notebook with all answers and observations
│   ├── answers_20.csv           10 questions answered by both models
│   ├── speed_memory.csv         Speed and memory table
│   ├── temperature_comparison.csv
│   ├── planted_fault.py         Shows a planted fault and its fix
│   ├── recovery-log.md          Problems met and how they were fixed
│   └── prospects.csv            10 businesses with contact details
├── day4/
│   ├── day4.md                  Where AI was used and for what
│   ├── day4_questions.ipynb     Notebook that asks both models 20 questions
│   ├── questions_20.csv         The 20 questions
│   ├── answers_40.csv           The 40 answers
│   ├── score_sheet.xlsx         Scoring guide, scores, results and failures
│   ├── scoring-guide.md         Scoring rules and why each answer got its score
│   ├── introduction-messages.md Messages for three imaginary businesses
│   ├── interview-notes.md       Imaginary interview
│   ├── capstone-draft.md        Capstone notes
│   └── recovery-log.md          Problems met and how they were fixed
└── day5/
    ├── README.md                How to run the notebook, and the final result
    ├── capstone_notebook.ipynb  Notebook with the 40 answers, speed and memory
    ├── answers_40.csv           The 40 answers and their times
    ├── speed_memory.csv         Speed and memory for each model
    ├── score_sheet.xlsx         Scoring rules, 40 scores, reasons and failures
    ├── comparison.py            Builds the table     → comparison_table.csv
    ├── recommendation.md        Chosen model and five failures
    ├── presentation.pptx        Slides for the 5-minute talk
    ├── feedback.md              Feedback received from 2 interns
    ├── day5.md                  Where AI was used and for what
    └── screenshots/             Screenshots of the Kaggle run
```

## Setup
Built with Python 3.13 on Windows. Run these in the main folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## How to run
Go into the `week1` folder first:

```powershell
cd week1
```

| What it does | Command |
|---|---|
| Run all tests | `python -m pytest day1 day2 -v` |
| Day 1: clean the dataset | `python -m day1.run_cleaning` |
| Day 2: count tokens | `python -m day2.count_tokens` |
| Day 2: compare spellings | `python -m day2.compare_spellings` |
| Day 2: predict the next words | `python -m day2.next_words` |
| Day 2: calculate daily tokens | `python -m day2.daily_tokens` |
| Day 3: show the planted fault | `python -m day3.planted_fault broken` |
| Day 3: show the fix | `python -m day3.planted_fault fixed` |
| Day 5: build the comparison table | `python -m day5.comparison` |

In VS Code, you can run the same commands from **Terminal > Run Task**.

**Before you run**
- **Day 1** needs the dataset, which is private and not in this repo. Save it as `week1/day1/data/raw/sample.csv`.
- **Day 2** needs the internet the first time. The next-word script downloads a model of about 1 GB.
- **Days 3, 4 and 5** need a GPU for their notebooks. Import one into [Kaggle](https://www.kaggle.com), choose the GPU T4 x2 accelerator, turn the internet on and select **Run All**.

## Tools
Python, pandas, pytest, tiktoken, Hugging Face Transformers, PyTorch, Kaggle and VS Code.
