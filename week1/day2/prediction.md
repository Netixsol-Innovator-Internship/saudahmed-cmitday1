# Task 1 – Prediction (written before counting)

Which form needs the most tokens: English, Roman Urdu or Urdu?

**Prediction: Urdu > Roman Urdu > English, for both models.**

- English is the main language in tokenizer training data, so common words are often one token.
- Roman Urdu uses Latin letters but its words are rare and have no fixed spelling, so they split into pieces.
- Urdu script uses 2 bytes per letter and is less common in training data, so it should split the most.
