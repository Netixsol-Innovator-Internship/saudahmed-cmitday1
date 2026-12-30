# Recovery Log – Week 1

## Day 3 – 30 December 2026

### 1. Planted Fault: Wrong Model Name
No planted fault was supplied for today, so this one was planted on purpose in `planted_fault.py`. It was run on the laptop, not on Kaggle.

- **Fault:** The model name was changed from `Qwen/Qwen3.5-2B` to `Qwen/Qwen3.5-2B-Chat`, which does not exist.
- **Problem:** Loading stopped with `OSError: Qwen/Qwen3.5-2B-Chat is not a local folder and is not a valid model identifier`.
- **Cause:** Hugging Face needs the exact model name. The error also mentions a private repository and a token, but a token would not fix a wrong name.
- **Solution:** Checked the name on the Hugging Face model page and corrected it.
- **Result:** The tokenizer loaded and turned "Hello shop" into 2 tokens.
- **Prevention:** Copy the model name from its Hugging Face page instead of typing it.

### 2. Real Fault: Library Version Conflict on Kaggle
- **Problem:** Loading Qwen3.5-2B stopped with `AttributeError: type object 'Qwen3_5VisionConfig' has no attribute 'create_subconfig'`.
- **Likely cause:** The first cell upgraded `transformers` while an older version was already loaded in memory, so old and new code were mixed.
- **Solution:** Restarted the Kaggle session and ran all cells again.
- **Result:** Both models loaded with transformers 5.27.1 and all 20 answers were saved.
- **Prevention:** Restart the session after upgrading a library.
