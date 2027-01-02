# Capstone draft: AI assistant for a computer repair shop

## 1. The business
An imaginary computer repair and cyber security shop with an owner and two technicians. Customers mostly use WhatsApp and phone calls. The details come from an imaginary interview written by AI, not from a real owner.

## 2. The problem
Staff stop repairs to answer the same questions about price, repair status and opening hours. Messages sent after closing wait until morning, and some customers go to another shop.

## 3. What I tested
I asked two open source models, Qwen3.5-2B and Qwen3.5-4B, the same 20 customer questions: 8 in English, 6 in Roman Urdu and 6 in Urdu. I scored all 40 answers myself from 0 to 2.

## 4. Results

| | Qwen3.5-2B | Qwen3.5-4B | Out of |
|---|---|---|---|
| English | 10 | 12 | 16 |
| Roman Urdu | 5 | 10 | 12 |
| Urdu | 3 | 12 | 12 |
| **Total** | **18** | **34** | **40** |
| Average time per answer | 3.76 s | 5.12 s | |

## 5. What I noticed
- **Qwen3.5-2B:** One answer did not estimate the price. The answers were not clear for a non-technical person. The Urdu answers had some wrong words, and the Roman Urdu answers used some Hindi words.
- **Qwen3.5-4B:** The answers were clear and had good detail, not too short and not too long. The language is professional, so a layman may struggle with it. It struggled with some answers, but they were not as bad as the 2B's.

## 6. Failures
Every answer I scored 0 counts as a failure. Six came from Qwen3.5-2B and one from Qwen3.5-4B. The causes were suggested by AI.

| Question | Model | Likely cause |
|---|---|---|
| 7. Water spilled on a laptop | 2B | Wrong knowledge: the steps were mixed up and unsafe |
| 8. Making a strong password | 2B | Wrong knowledge: it called easy passwords very strong |
| 11. Price of a screen | 2B | Missing information: it had no price list |
| 16. Getting deleted photos back | 2B | Misunderstood question: it said photos can come back if they were not deleted |
| 18. Using a USB found on the road | 2B | Misunderstood question: it talked about dust, not viruses |
| 19. Warranty after repair | 2B | Made-up answer: it invented 12 months |
| 12. Is my laptop ready? | 4B | Wrong language: it answered an English question in Roman Urdu, and made up that the laptop was ready |

## 7. My choice and next step
I would use **Qwen3.5-4B**, because its answers are the best and explain the problem rightly.

In the imaginary interview, the owner said the AI should never decide these by itself:
- Final prices
- Warranty promises
- Whether a laptop is ready, unless it checks the shop's records

**Next step:** give the model the shop's prices, warranty rules and repair records, then ask the same 20 questions again.
