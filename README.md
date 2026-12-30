# -cmit-practice
Week 1 AI Engineering Practice

```
week1/
├── day1/   Data cleaning and environment setup (report: day1.md)
├── day2/   How an LLM reads text (report: day2.md)
└── day3/   Running open source models (notebook: day3_models.ipynb)
```

| Day | Topic | Report |
|---|---|---|
| 1 | Data cleaning and environment setup | [day1.md](week1/day1/day1.md) |
| 2 | Tokens and next-word prediction | [day2.md](week1/day2/day2.md) |
| 3 | Running open source models | [day3_models.ipynb](week1/day3/day3_models.ipynb) |

## Setup
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run
Run all commands from the `week1` folder:
```powershell
cd week1
python -m pytest day1 day2 -v
python -m day1.run_cleaning
python -m day2.count_tokens
```
The Day 1 dataset is private, so it is not in this repo. Put it at `week1/day1/data/raw/sample.csv`.
