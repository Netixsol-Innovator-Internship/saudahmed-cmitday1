# Day 2 – How an LLM Reads Text

**Question:** How do models split English, Roman Urdu and Urdu into tokens, and how do they pick the next word?

**Models:** GPT-4o tokenizer (`o200k_base`) and Qwen2-0.5B-Instruct. Qwen2 also made the next-word predictions, running on my laptop.

**Data:** 10 general tech sentences and 10 customer messages for an imaginary computer repair and cyber security shop. I made up both sets, as no sample sentences were supplied.

## 1. Prediction and result (Tasks 1, 2, 3 and 5)
Prediction, written before counting: **Urdu > Roman Urdu > English** for both models.

| Total tokens | English | Roman Urdu | Urdu |
|---|---|---|---|
| GPT-4o, sample set | 75 | 119 | 117 |
| GPT-4o, shop set | 85 | 144 | 164 |
| **GPT-4o, all 20** | **160** | **263** | **281** |
| Qwen2, sample set | 76 | 131 | 237 |
| Qwen2, shop set | 85 | 156 | 330 |
| **Qwen2, all 20** | **161** | **287** | **567** |

- The prediction was right for Qwen2, where Urdu needs 3.5 times as many tokens as English.
- It was only partly right for GPT-4o. Urdu is highest overall, but Roman Urdu is slightly higher in the sample set.
- The same Urdu text costs twice as many tokens in Qwen2 as in GPT-4o, so the tokenizer matters as much as the language.

## 2. Spelling comparison (Task 4)
Tokens are shown as GPT-4o / Qwen2.

| Word | Spelling 1 | Spelling 2 | Spelling 3 |
|---|---|---|---|
| safe | mehfooz 3 / 4 | mahfooz 3 / 3 | mehfuz 3 / 4 |
| information | maloomat 3 / 3 | malumat 2 / 2 | maloomaat 3 / 3 |
| need | zaroorat 3 / 3 | zarurat 2 / 2 | zarorat 2 / 3 |
| want | chahiye 3 / 3 | chahye 3 / 3 | chaiye 2 / 2 |

Each spelling splits into different pieces, so the model sees one word as three different inputs. A shorter spelling is not always cheaper.

## 3. Next-word prediction (Task 6)

| Prompt | Top 5 next words (probability) |
|---|---|
| To keep your account safe, use a strong | password (57.6%), and (10.0%), security (1.2%), combination (0.6%), passcode (0.5%) |
| Apna password kisi ko | chahiye (5.7%), samajhne (4.2%), kaise (2.9%), toh (2.4%), apna (2.1%) |
| اپنا پاس ورڈ کسی کو | اپنا (10.2%), میلیون (6.2%), کوچکی (4.8%), بیشتر (4.8%), پیش (4.5%) |

The model is confident in English and unsure in the other two. It missed the natural answer "mat" (don't), and some Urdu guesses are Persian words. The model scores tokens, so each percentage is for the first token of the word. I kept only tokens that start a new word.

## 4. Daily tokens for 200 messages (Task 7)
Formula: 200 × (63 instruction tokens + average shop message + reply).

| Form | GPT-4o tokens per day | Qwen2 tokens per day | GPT-4o mini cost per month |
|---|---|---|---|
| English | 20,300 | 20,300 | $0.17 |
| Roman Urdu | 25,080 | 26,320 | $0.24 |
| Urdu | 24,680 | 37,400 | $0.23 |

The instructions and reply are my assumptions, and chat history is not included. The cost uses 30 days at [$0.15 input and $0.60 output per million tokens](https://developers.openai.com/api/docs/models/gpt-4o-mini), checked on 29 December 2026. OpenAI now marks this model as deprecated.

## 5. What I learned
- **Tokens:** models read pieces of text, not words. Common English words are often one token.
- **Attention:** the model weighs the earlier tokens to decide which ones matter for the next one. "Account safe" and "strong" point to "password".
- **Context limit:** Qwen2 holds 32,768 tokens, about 849 English exchanges (message and reply) but only 263 in Urdu.
- **Cost and speed:** more tokens cost more, and long replies are slower because they are generated one token at a time.

**Limits:** 20 sentences is a small test, and Qwen2-0.5B is a very small model.

## How to run
In VS Code, choose **Terminal > Run Task > Day 2: run all**. To test, run `python -m pytest day2 -v` from the `week1` folder.
