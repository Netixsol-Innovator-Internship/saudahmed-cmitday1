"""Task 7: daily tokens for a shop that receives 200 messages a day.

Each message costs: instructions + customer message + reply.
Customer messages use the measured average of the 10 business sentences.

Run: python -m day2.daily_tokens
"""
import pandas as pd

from day2.count_tokens import FORMS, build_counts
from day2.tokenizers_setup import ENCODERS, count_tokens

MESSAGES_PER_DAY = 200
DAYS_PER_MONTH = 30
OUTPUT = "day2/daily_token_calculation.csv"

# GPT-4o mini, USD per 1 million tokens. Checked 29 December 2026:
# https://developers.openai.com/api/docs/models/gpt-4o-mini
INPUT_PRICE = 0.15
OUTPUT_PRICE = 0.60

# Assumption: these instructions are sent again with every message
INSTRUCTIONS = (
    "You are the customer assistant of a computer repair and cyber security shop. "
    "Answer questions about repairs, prices, viruses and data backup. "
    "Reply in the language the customer uses. Keep replies short and polite. "
    "Never ask for a password. If you do not know a price, say that a team member will confirm it."
)

# Assumption: a typical reply, with the same meaning in each form
REPLIES = {
    "english": "Yes, we can help you with this. Please bring your laptop to the shop, "
               "and our team will check it and tell you the price today.",
    "roman_urdu": "Ji haan, hum is mein aap ki madad kar sakte hain. Baraye meharbani apna laptop "
                  "dukaan par le aayein, hamari team aaj check kar ke qeemat bata degi.",
    "urdu": "جی ہاں، ہم اس میں آپ کی مدد کر سکتے ہیں۔ براہ مہربانی اپنا لیپ ٹاپ "
            "دکان پر لے آئیں، ہماری ٹیم آج چیک کر کے قیمت بتا دے گی۔",
}


def daily_total(instructions, message, reply, messages=MESSAGES_PER_DAY):
    """Return (input, output, total) tokens for one day."""
    input_tokens = round((instructions + message) * messages)
    output_tokens = round(reply * messages)
    return input_tokens, output_tokens, input_tokens + output_tokens


def build_calculation():
    counts = build_counts()
    business = counts[counts["set"] == "business"]
    rows = []
    for model in ENCODERS:
        averages = business.groupby("form")[f"{model}_tokens"].mean()
        for form in FORMS:
            instructions = count_tokens(INSTRUCTIONS, model)
            reply = count_tokens(REPLIES[form], model)
            day_in, day_out, day_total = daily_total(instructions, averages[form], reply)
            cost = None  # Qwen2 runs locally, so it has no token price
            if model == "gpt4o":
                day_cost = (day_in * INPUT_PRICE + day_out * OUTPUT_PRICE) / 1_000_000
                cost = round(day_cost * DAYS_PER_MONTH, 2)
            rows.append({
                "model": model,
                "form": form,
                "instruction_tokens": instructions,
                "avg_message_tokens": averages[form],
                "reply_tokens": reply,
                "messages_only_per_day": round(averages[form] * MESSAGES_PER_DAY),
                "input_per_day": day_in,
                "output_per_day": day_out,
                "total_per_day": day_total,
                "usd_per_month": cost,
            })
    return pd.DataFrame(rows)


if __name__ == "__main__":
    table = build_calculation()
    table.to_csv(OUTPUT, index=False, encoding="utf-8-sig")
    print(table.to_string(index=False))
    print("Saved", OUTPUT)
