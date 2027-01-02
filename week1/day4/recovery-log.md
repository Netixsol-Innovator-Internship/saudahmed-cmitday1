# Recovery log – Day 4, 31 December 2026

### 1. Real fault: no internet on Kaggle
- **Problem:** The install cell stopped with `Failed to resolve 'pypi.org'`.
- **Cause:** The notebook's internet was turned off.
- **Solution:** Turned it on in Settings.
- **Result:** The library installed.
- **Prevention:** Check the GPU and the internet before running the first cell.

### 2. Real fault: old library still in memory
- **Problem:** Loading Qwen3.5-2B stopped with `AttributeError: type object 'Qwen3_5VisionConfig' has no attribute 'create_subconfig'`. The same error happened on Day 3.
- **Likely cause:** The first run, without internet, loaded the older `transformers`. The new version was installed after that, so old and new code were mixed.
- **Solution:** Restart the session and run all cells again.
- **Result:** Both models loaded with transformers 5.27.1 and all 40 answers were saved.
- **Prevention:** Restart the session after installing a new version of a library.
