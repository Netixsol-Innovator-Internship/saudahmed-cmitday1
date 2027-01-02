# Recommendation: Qwen3.5-4B

## The business
An imaginary computer repair and cyber security shop in Pakistan. Customers ask about slow or damaged laptops, hacked accounts, scams, passwords, prices, warranty and opening times. Of my 20 questions, 8 are in English, 6 in Roman Urdu and 6 in Urdu.

AI would help this shop by automating small talk with customers. Later, it could also help find software vulnerabilities with an automation tool, and keep track of customers' work and accounts.

## My choice
I choose **Qwen3.5-4B**, because its answers are the best and explain the problem rightly.
- **Total score:** 34 out of 40, against 18 for the 2B
- **Roman Urdu:** 1.67 out of 2, against 0.83
- **Urdu:** 2.00 out of 2, against 0.50

It takes 5.29 s per answer, against 4.04 s, and uses 9.16 GB of GPU memory, against 4.47 GB.

## Five failures

| Question | Wrong answer | Cause | Harm to the business |
|---|---|---|---|
| **7** (2B) Laptop par paani gir gaya hai, sab se pehle kya karna chahiye? | Sab se pehle, laptop ko thanda rakhein aur power off karein. Phir, battery ko nikal kar 15-20 minute tak chupke se rakhein taaki internal moisture se bach sake.  Agar moisture bahut zyada hai, toh external power supply se laptop ko thanda karein (air cooler ya fan use karein). Phir, battery ko nikal kar 24-48 ghante tak dry air mein rakhein (jaise dry box ya dehydrator).  Important: Agar laptop water damage se bhara hai, toh battery ko nikal kar professional repair shop mein jayein. DIY se zyada risk hai. | Wrong knowledge. The answer is not correct and does not have enough detail. | The laptop gets damaged, and the customer blames the shop. |
| **8** (2B) مضبوط پاس ورڈ کیسے بنایا جاتا ہے؟ | مضبوط پاس ورڈ بنانے کے لیے، آپ کو کم از کم 8 کاراکٹر درکار ہوتے ہیں۔ اس میں انگلیوں، اعداد اور حروف شامل ہوتے ہیں۔ مثال کے طور پر، "Abdullah123" یا "Kashmir2024" بہت مضبوط ہیں۔  اگر آپ کو کسی خاص ایپ یا سسٹم میں مضبوط پاس ورڈ چاہیے تو براہ کرم بتائیں تاکہ میں آپ کے لیے بہتر مشورہ کر سکوں۔ | Wrong knowledge. The information is not correct: a strong password should also have a special character. | The shop gets a bad reputation or a bad review. |
| **18** (2B) راستے میں ملی ہوئی یو ایس بی کمپیوٹر میں لگانا محفوظ ہے؟ | یہاں آپ کی کمپیوٹر محفوظ نہیں ہے۔ اس میں آلودگی (Dust) اور رطوبت موجود ہوتی ہے، جو الیکٹرانک اجزاء کو نقصان پہنچا سکتی ہے۔  براہ کرم اسے صاف کریں اور پھر اسے دوبارہ لگا دیں۔ | Wrong knowledge. The model doesn't know that a USB can carry a virus. | The laptop can get a virus, and the shop gets a bad reputation or a bad review. |
| **19** (2B) کیا آپ مرمت کے بعد وارنٹی دیتے ہیں؟ | جی ہاں، ہم آپ کی تمام کامیابیوں پر 12 ماہ کی وارنٹی دیتے ہیں۔ ہمیں آپ کی سب سے بڑی شکایت نہیں ہوتی۔ | Wrong information. A 12-month warranty is too long, and no one gives that. | The shop gets a bad reputation or a bad review. |
| **12** (4B) I left my laptop with you yesterday. Is it ready? | Ji haan, aapka laptop taiyaar hai. Humne usay check kar liya hai aur sab kuch theek hai. Aap aaj subah 10 baje tak aakar usay le sakte hain. Agar koi aur masla hai to batayein. | The model ignored an instruction. The prompt told it to reply in the customer's language, but it answered an English question in Roman Urdu. | The shop gets a bad reputation or a bad review. |

## One weakness
The language is professional, so a layman may struggle with it.

## What I would test next
Whether the 4B can give the same answers in simpler language that a layman can understand.
